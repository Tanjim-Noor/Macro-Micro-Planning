"""Preview or install Markdown planning files without replacing project records."""
import argparse
import hashlib
import json
import re
from pathlib import Path

templates = Path(__file__).resolve().parents[1] / 'assets/templates'
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('root', type=Path)
parser.add_argument('--track', action='append', metavar='SLUG:PREFIX:NAME')
parser.add_argument('--apply', action='store_true')
parser.add_argument('--upgrade', action='store_true',
                    help='Refresh stock v1.0 templates and workflow without rewriting live records')
args = parser.parse_args()
if args.upgrade and args.track:
    parser.error('Upgrade before adding tracks')
root = args.root.resolve(strict=True)
if not root.is_dir():
    parser.error('Expected a project directory')
if args.upgrade and not (root/'planning/README.md').is_file():
    parser.error('Upgrade requires an existing planning index')
legacy = json.loads(Path(__file__).with_name('v1-template-hashes.json').read_text(encoding='utf8'))
changes = {}
dirs = set()


def render(key, **values):
    data = (templates / (key + '.md')).read_text(encoding='utf8')
    for k, v in values.items():
        data = data.replace('{{'+k+'}}', v)
    return data


def safe(path):
    for item in [path, *path.parents]:
        if item == root:
            break
        if item.is_symlink() or getattr(item, 'is_junction', lambda: False)():
            parser.error('Review linked path manually ' + str(item))
        if item != path and item.exists() and not item.is_dir():
            parser.error('Invalid directory ' + str(item))
    if not path.resolve().is_relative_to(root):
        parser.error('Outside root')
    return path


def read(path):
    safe(path)
    if path.exists() and not path.is_file():
        parser.error('Expected a file ' + str(path))
    return path.read_bytes() if path.exists() else None


def stock(text, key):
    # Compare whole v1.0 templates across platforms, including locally installed copies.
    canonical = text.replace('\r\n', '\n').strip()
    return hashlib.sha256(canonical.encode()).hexdigest() == legacy[key]


def add(path, body, key=None):
    before = read(path)
    if before is None:
        changes[path] = (None, body.encode())
    elif args.upgrade and key in legacy:
        text = before.decode('utf-8-sig')
        if text.replace('\r\n', '\n').strip() == body.strip():
            return
        if not stock(text, key):
            print('Preserve customised file. Compare manually:', path)
            return
        if '\r\n' in text:
            body = body.replace('\n', '\r\n')
        encoding = 'utf-8-sig' if before.startswith(b'\xef\xbb\xbf') else 'utf8'
        changes[path] = before, body.encode(encoding)


p = root / 'planning'
index = p / 'README.md'
old = read(index)
data = old.decode('utf8') if old is not None else render(
    'planning-index', project=root.name,
    introduction=f'This is the starting point for planning {root.name}. '
                 'The project goal and current progress still need to be confirmed. '
                 'Read the existing project files before deciding what to tackle first.')
marker = '<!-- TRACKS -->'
safe(p / 'macro-plans/TEMPLATE.md')
tracks = {}
for file in (p / 'macro-plans').glob('*.md'):
    if file.name == 'TEMPLATE.md':
        continue
    body = read(file).decode('utf8')
    fields = dict(re.findall(r'^- (Track|Prefix): (.+)$', body.replace('\r',''), re.M))
    if len(fields) != 2 or fields['Track'] in tracks or fields['Prefix'] in tracks.values():
        parser.error('Map existing macros manually before adoption')
    tracks[fields['Track']] = fields['Prefix']
    if 'macro-plans/'+file.name not in data:
        parser.error('Reconcile unindexed macro ' + file.name)

if args.upgrade and not tracks:
    parser.error('No compatible tracks found. Follow the manual migration guide.')
for spec in args.track or ([] if tracks else ['track-a:A:Delivery']):
    if not re.fullmatch(r'[a-z][a-z0-9-]*:[A-Z]+:[\w][\w -]*', spec):
        parser.error('Use track-a:FE:Interface or equivalent')
    track, prefix, name = spec.split(':')
    if track == 'maintenance':
        parser.error('Reserved track')
    slug = re.sub('[^a-z0-9]+', '-', name.lower()).strip('-') or prefix.lower()
    file = p / 'macro-plans' / (track+'-'+slug+'.md')
    if track in tracks:
        if tracks[track] != prefix or not file.exists():
            parser.error('Conflicting track ' + track)
        continue
    if prefix in tracks.values() or data.count(marker) != 1 or file in changes or file.exists():
        parser.error('Check prefix, filename and index marker before adding tracks')
    tracks[track] = prefix
    add(file, render('macro-plan', track=track, prefix=prefix, name=name,
                     introduction=f'This plan will organise the {name} work into milestones. '
                                  'No milestone has been recorded here yet. '
                                  'First confirm the intended outcome and how to check it.'))
    row = f'| [{name}](macro-plans/{file.name}) | pending discovery | none planned | none | none | none | define the first milestone and its acceptance criteria |'
    data = data.replace(marker, row + ('\r\n' if '\r\n' in data else '\n') + marker)
if data.encode() != old:
    changes[index] = old, data.encode()
for target, key in [('workflow','workflow'),('decisions-log','decisions-log'),
                    ('archive/README','archive-index'),('maintenance/TEMPLATE','maintenance-plan'),
                    ('macro-plans/TEMPLATE','macro-plan'),('micro-plans/TEMPLATE','micro-plan'),
                    ('reviews/TEMPLATE','review'),('handoffs/TEMPLATE','handoff')]:
    add(p / (target+'.md'), render(key), key)
for section in ['micro-plans','reviews','handoffs']:
    for directory in [p/section/t for t in tracks] + [p/'maintenance'/section]:
        safe(directory/'check')
        if not directory.exists():
            dirs.add(directory)

for target in ['AGENTS.md','CLAUDE.md','.claude/CLAUDE.md','GEMINI.md','.github/copilot-instructions.md']:
    file = root / target
    safe(file)
    found = [q for q in file.parent.glob('*') if q.name.lower() == file.name.lower()]
    if len(found) > 1:
        parser.error('Ambiguous instruction filename')
    file = found[0] if found else file
    before = read(file)
    if before is None and target != 'AGENTS.md':
        continue
    text = (before or b'').decode('utf8')
    nl = '\r\n' if '\r\n' in text else '\n'
    block = render('agent-instructions',base='../' if '/' in target else '').strip().replace('\n',nl)
    first, last = block.splitlines()[0], block.splitlines()[-1]
    if first in text or last in text:
        if text.count(first)!=1 or text.count(last)!=1 or text.index(first)>text.index(last):
            parser.error('Repair instruction markers ' + str(file))
        start, end = text.index(first), text.index(last)+len(last)
        if text[start:end] != block:
            key = 'instructions-nested' if '/' in target else 'instructions-root'
            if not stock(text[start:end], key):
                print('Preserve customised planning section. Compare manually:', file)
                continue
            print('Refresh planning section in', file)
        text = text[:start]+block+text[end:]
    else:
        text += (nl*2 if text else '')+block+nl
    if text.encode()!=before:
        changes[file] = before,text.encode()

for folder in sorted(dirs):
    print('mkdir',folder)
for file,(before,after) in changes.items():
    print('create' if before is None else 'update',file)
if args.apply:
    for folder in dirs:
        folder.mkdir(parents=True,exist_ok=True)
    for file,(before,after) in changes.items():
        if read(file)!=before:
            parser.error('Changed during setup ' + str(file))
        file.parent.mkdir(parents=True,exist_ok=True)
        with file.open('xb' if before is None else 'wb') as stream:
            stream.write(after)
print('Applied' if args.apply else 'Preview',len(changes),'files',len(dirs),'directories')
