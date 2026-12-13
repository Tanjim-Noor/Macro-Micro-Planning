"""Check portable planning conventions without editing files."""
import argparse
import re
from pathlib import Path
from urllib.parse import unquote

cli = argparse.ArgumentParser(description=__doc__)
cli.add_argument('root',type=Path)
root = cli.parse_args().root.resolve()
p = root/'planning'
errors = []
warnings = []
states = 'planned active blocked in-review completed superseded'.split()
docs = {}


def check(ok,file,reason):
    if not ok:
        errors.append(f'{file.relative_to(root)} - {reason}')


def read(file):
    if file not in docs:
        valid = file.is_file() and file.resolve().is_relative_to(root)
        check(valid,file,'missing or outside project')
        docs[file] = file.read_text(encoding='utf-8-sig') if valid else ''
    return docs[file]


def fields(file,*required):
    body = read(file)
    pairs = re.findall(r'^- ([^:\n]+):[ \t]*(.*)$',body,re.M)
    result = dict(pairs)
    check(len(pairs)==len(result),file,'duplicate field')
    for key in required:
        check(result.get(key,'').strip().lower() not in ('','pending','tbd','none','pending discovery'),file,'missing '+key)
    check('{{' not in body,file,'unfilled prompts')
    return result


def links(file,text):
    for target in re.findall(r'\]\(([^)\n]+)\)',text):
        path = unquote(target.split('#')[0].strip('<>'))
        if path and not re.match(r'^[a-z]+:',path,re.I):
            yield (file.parent/path).resolve()


def rows(file):
    return [[v.strip() for v in r.strip('|').split('|')] for r in read(file).splitlines() if r.startswith('|')]


def linked(file,target,text=None):
    return target.resolve() in links(file,read(file) if text is None else text)


index = p/'README.md'
register = p/'maintenance/TEMPLATE.md'
for name in ['README','workflow','decisions-log','archive/README','maintenance/TEMPLATE',
             'macro-plans/TEMPLATE','micro-plans/TEMPLATE','reviews/TEMPLATE','handoffs/TEMPLATE']:
    read(p/(name+'.md'))
# Old projects retain their original index. New records copied into them
# carry the marker individually, including interim reviews and handoffs.
marker = '<!-- planning:1.1 -->'
new_project = marker in read(index)


def check_opening(file):
    body = read(file)
    required = new_project or marker in body
    heading = re.search(r'^# [^\n]+$', body, re.M)
    rest = body[heading.end():].lstrip() if heading else ''
    # Stop before metadata or a new block even when blank lines are missing.
    paragraph = []
    for line in rest.splitlines():
        if not line.strip() or re.match(r'^\s*(?:[#|>]|[-+*]\s|\d+[.)]\s|<|~~~|```)', line):
            break
        paragraph.append(line.strip())
    opening = ' '.join(paragraph)
    messages = errors if required else warnings
    if '{{' in opening or opening.lower().strip('. ') in {'pending','none','tbd','todo'}:
        messages.append(f'{file.relative_to(root)} - unresolved opening paragraph')
    elif not re.search(r'[^\W_]', opening):
        messages.append(f'{file.relative_to(root)} - missing opening paragraph after title')


for document in [index, register, p/'decisions-log.md', p/'archive/README.md']:
    check_opening(document)
for pattern in ['macro-plans/*.md', 'micro-plans/*/*.md', 'reviews/*/*.md',
                'handoffs/*/*.md', 'maintenance/micro-plans/*.md',
                'maintenance/reviews/*.md', 'maintenance/handoffs/*.md']:
    for document in sorted(p.glob(pattern)):
        if document.name != 'TEMPLATE.md':
            check_opening(document)

for name in ['AGENTS.md','CLAUDE.md','.claude/CLAUDE.md','GEMINI.md','.github/copilot-instructions.md']:
    f = root/name
    matches = [q for q in f.parent.glob('*') if q.name.lower()==f.name.lower()]
    if matches or name=='AGENTS.md':
        f = matches[0] if matches else f
        section = re.findall(r'<!-- BEGIN MACRO MICRO PLANNING -->(.*?)<!-- END MACRO MICRO PLANNING -->',read(f),re.S)
        check(len(section)==1 and linked(f,index,section[0]) and linked(f,p/'workflow.md',section[0]),f,'instruction block')
tracks = {}
prefixes = set()
for macro in (p/'macro-plans').glob('*.md'):
    if macro.name=='TEMPLATE.md':
        continue
    m = fields(macro,'Track','Prefix','Next','Status')
    t = m.get('Track','')
    prefix = m.get('Prefix','')
    if not re.fullmatch('[a-z][a-z0-9-]*',t) or t=='maintenance':
        check(False,macro,'invalid track')
        continue
    check(t not in tracks and prefix not in prefixes and re.fullmatch('[A-Z]+',prefix),macro,'duplicate track or invalid prefix')
    tracks[t] = macro,m
    prefixes.add(prefix)
    check(m.get('Status') in states,macro,'invalid status')
    milestones = [r for r in rows(macro) if len(r)==5 and re.fullmatch(re.escape(prefix)+r'\d+',r[0])]
    check(len({r[0] for r in milestones})==len(milestones),macro,'duplicate milestone')
    if m.get('Milestone')!='none':
        check('No milestone has been recorded here yet.' not in read(macro),
              macro, 'replace the setup opening with actual progress')
        check('The project goal and current progress still need to be confirmed.' not in read(index),
              index, 'replace the setup opening with the project goal and current position')
        check(any(r[0]==m.get('Milestone') and r[2]==m.get('Status') for r in milestones),macro,'stale milestone row')
    record = [row for row in rows(index) if len(row)==7 and linked(index,macro,row[0])]
    check(len(record)==1,macro,'index row')
    if record:
        row = record[0]
        for key in ['Milestone','Status']:
            check(m.get(key,'?') in row[2].split(),index,t+' stale '+key)
        check(m.get('Next','?') in row[6],index,t+' stale next action')
        for i,key in enumerate(['Current','Latest review','Latest handoff'],3):
            value = m.get(key,'')
            targets = list(links(macro,value))
            check((value==row[i]=='none') or (len(targets)==1 and targets==list(links(index,row[i]))),index,t+' stale '+key)
            if targets:
                check(targets[0].parent==p/['micro-plans','reviews','handoffs'][i-3]/t,macro,'wrong owner for '+key)
check(tracks,index,'no tracks')
tracks['maintenance'] = register,{}
ids = set()
for folder in (p/'micro-plans').glob('*/'):
    if folder.is_dir():
        check(folder.name in tracks and folder.name!='maintenance',folder,'unregistered track')
for t,(macro,m) in tracks.items():
    maintenance = t=='maintenance'
    def directory(key):
        return p/'maintenance'/key if maintenance else p/key/t
    active = []
    current = list(links(macro,m.get('Current','')))
    if not maintenance and m.get('Status')=='active':
        check(current,macro,'active milestone without current plan')
    for plan in directory('micro-plans').glob('*.md'):
        a = fields(plan,'ID','Track','Status','Milestone','Scope','Outputs','Acceptance','Next')
        ident = a.get('ID','')
        status = a.get('Status')
        pattern = r'MNT-\d{8}-\d{2,}' if maintenance else re.escape(m.get('Prefix',''))+r'\d+-\d{2,}'
        check(re.fullmatch(pattern,ident) and plan.stem.startswith(ident+'-') and ident not in ids,plan,'invalid or duplicate ID')
        ids.add(ident)
        check(a.get('Track')==t and (maintenance or a.get('Milestone')==ident.split('-')[0]),plan,'track or milestone mismatch')
        check(status in states,plan,'invalid status')
        check(linked(plan,macro,a.get('Macro','')),plan,'missing macro link')
        table = [r for r in rows(macro) if len(r)==5 and linked(macro,plan,r[0])]
        check(len(table)==1 and table[0][1]==status,macro,'missing or stale row for '+ident)
        if not maintenance:
            check(any(r[0]==a.get('Milestone') for r in rows(macro)),plan,'unknown milestone')
            if plan in current and status=='active':
                check(m.get('Status')=='active',macro,'active plan under inactive milestone')
        if status=='active':
            active.append(plan)
        if status in ('active','in-review') and not maintenance:
            check(plan in current,plan,'current pointer mismatch')
        if plan in current:
            check(status not in ('completed','superseded') and a.get('Next')==m.get('Next') and a.get('Milestone')==m.get('Milestone'),plan,'stale current plan or next action')
        if status!='completed':
            continue
        steps = [r for r in rows(plan) if len(r)==4 and r[0].isdigit()]
        check(steps and all(r[2]=='completed' and r[3].lower() not in ('','pending','none','tbd') for r in steps),plan,'incomplete steps or evidence')
        review = directory('reviews')/plan.name
        handoff = directory('handoffs')/plan.name
        b = fields(review,'Reviewer','Evidence','Next')
        c = fields(handoff,'Outcome','Evidence','Successor','Next')
        check(b.get('Type') in ('self-review','independent') and b.get('Scope')=='full' and b.get('Verdict')=='pass',review,'full passing review required')
        matrix = rows(review)[2:]
        check(matrix and all(len(r)==3 and all(r) for r in matrix),review,'missing review matrix')
        for f,d in [(plan,a),(review,b),(handoff,c)]:
            check(d.get('ID')==ident and d.get('Track')==t,f,'ID or track mismatch')
            for key,dest in [('Plan',plan),('Review',review),('Handoff',handoff)]:
                if dest!=f:
                    check(linked(f,dest,d.get(key,'')),f,'missing '+key+' link')
        check(table and linked(macro,review,table[0][2]) and linked(macro,handoff,table[0][3]),macro,'missing closure links '+ident)
        if not maintenance:
            check(m.get('Latest review')!='none' and m.get('Latest handoff')!='none',macro,'missing latest pointers')
    check(len(active)<=1,macro,'multiple active plans')
for file in p.rglob('*.md'):
    if file.name!='TEMPLATE.md':
        for target in links(file,read(file)):
            check(target.is_relative_to(root) and target.exists(),file,'broken or external local link '+str(target))
for warning in warnings:
    print('Legacy warning:', warning)
for error in errors:
    print(error)
print(len(ids),'plans checked,',len(errors),'errors')
raise SystemExit(int(bool(errors)))
