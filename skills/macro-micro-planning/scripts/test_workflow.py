"""Local smoke tests. Run with python scripts/test_workflow.py."""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

base = Path(__file__).resolve().parent


def run(script,*args,ok=True):
    result = subprocess.run([sys.executable,str(base/(script+'.py')),str(root),*args],
                            text=True,capture_output=True)
    if result.returncode != (0 if ok else 1):
        raise AssertionError(result.stdout+result.stderr)
    return result.stdout


def save(file,text):
    file.write_text(text,encoding='utf8')


def opening(body, paragraph):
    title, _, details = body.split('\n\n', 2)
    return f'{title}\n\n{paragraph}\n\n{details}'


def snapshot():
    return {f:f.read_bytes() for f in root.rglob('*') if f.is_file()}


def render(key,**values):
    body = (base.parent/'assets/templates'/(key+'.md')).read_text(encoding='utf8')
    return re.sub(r'{{(.*?)}}',lambda x: values.get(x[1],'recorded'),body)


with tempfile.TemporaryDirectory(prefix='Planning test ') as temp:
    root = Path(temp)
    run('initialize')
    assert not list(root.iterdir())
    run('initialize','--apply')
    run('validate')
    run('initialize','--apply')
    assert '0 files' in run('initialize')

with tempfile.TemporaryDirectory(prefix='Running project ') as temp:
    root = Path(temp)
    for name in ('Claude.md','AGENTS.md','GEMINI.md','.claude/CLAUDE.md','.github/copilot-instructions.md','roadmap.md'):
        path = root/name
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(b'Existing rules\r\n')
    args = ('--track','track-a:FE:Interface','--track','track-b:BE:Services','--apply')
    run('initialize',*args)
    before = snapshot()
    run('initialize',*args)
    assert snapshot()==before and (root/'Claude.md').read_bytes().startswith(b'Existing rules\r\n')
    run('validate')
    p = root/'planning'
    macro = p/'macro-plans/track-a-interface.md'
    index = p/'README.md'
    stem = 'FE1-01-index.md'
    plan,review,handoff = [p/k/'track-a'/stem for k in ('micro-plans','reviews','handoffs')]
    def link(folder,depth=2):
        return '[record]('+'../'*depth+folder+'/track-a/'+stem+')'
    values = dict(id='FE1-01',track='track-a',milestone='FE1',**{
        'macro-link':'[macro](../../macro-plans/track-a-interface.md)',
        'plan-link':link('micro-plans'),'review-link':link('reviews'),
        'self-review or independent':'self-review','full or phase':'full',
        'pass, conditional, blocked or rework':'pass'})
    save(plan,render('micro-plan',**values).replace('planned','completed').replace(
        'Review: pending','Review: '+link('reviews')).replace('Handoff: pending','Handoff: '+link('handoffs')).replace(
        '| pending |','| fixture passed |'))
    save(review,render('review',**values).replace('Handoff: pending','Handoff: '+link('handoffs')))
    save(handoff,render('handoff',**values))
    body = macro.read_text(encoding='utf8').replace('Latest review: none','Latest review: '+link('reviews',1)).replace(
        'Latest handoff: none','Latest handoff: '+link('handoffs',1))
    save(macro,body.replace('Milestone: none','Milestone: FE1').replace('Status: planned','Status: completed').replace(
        '| Plan |','| FE1 | index | completed | fixture passed | none |\n\n| Plan |').replace(
        '[Planning]',f"| {link('micro-plans',1)} | completed | {link('reviews',1)} | {link('handoffs',1)} | fixture |\n\n[Planning]"))
    save(index,index.read_text(encoding='utf8').replace('none planned | none | none | none |',
        f"FE1 completed | none | {link('reviews',0)} | {link('handoffs',0)} |",1))
    summaries = {
        index: "The catalogue now supports search. The interface team can start connecting it.",
        macro: "The index is ready. Its first check found the expected product.",
        plan: "We built the index and found the sample product. The next step is to test queries.",
        review: "The sample search returned one product. Nothing blocks the next query test.",
        handoff: "The index is ready. Start with the [sample query](../../../roadmap.md).",
    }
    for file,summary in summaries.items():
        save(file,opening(file.read_text(encoding='utf8'),summary))
    run('validate')
    for file,summary in summaries.items():
        original = file.read_text(encoding='utf8')
        save(file,original.replace(summary,''))
        assert 'missing opening' in run('validate',ok=False)
        save(file,original)
    phase = review.with_name('FE1-01-index-r01.md')
    save(phase,opening(review.read_text(encoding='utf8'),'{{Write a summary}}'))
    assert 'unresolved opening' in run('validate',ok=False)
    save(phase,opening(phase.read_text(encoding='utf8'),'The data is missing. Ask the owner for the file.'))
    run('validate')
    for file,old,new in [(review,'pass','blocked'),(review,'full','phase'),(review,'pass','rework'),
                         (review,'pass','conditional'),(index,'FE1 completed','FE1 active'),
                         (plan,'fixture passed','pending'),(macro,'define the first','pause the first')]:
        original = file.read_text(encoding='utf8')
        save(file,original.replace(old,new))
        run('validate',ok=False)
        save(file,original)
    originals = {f:f.read_text(encoding='utf8') for f in (macro,index,plan)}
    save(plan, originals[plan].replace('completed','active'))
    save(macro, originals[macro].replace('completed','active').replace('Current: none','Current: '+link('micro-plans',1)).replace('define the first milestone and its acceptance criteria','recorded'))
    save(index, originals[index].replace('FE1 completed | none','FE1 active | '+link('micro-plans',0)).replace('define the first milestone and its acceptance criteria','recorded',1))
    run('validate')
    save(plan,plan.read_text(encoding='utf8').replace('Next: recorded','Next: verify checkpoint'))
    assert 'stale current' in run('validate',ok=False)
    for f,original in originals.items():
        save(f,original)
    for status in ('planned','blocked','in-review'):
        save(plan, originals[plan].replace('- Status: completed','- Status: '+status))
        save(macro, originals[macro].replace('completed',status).replace(
            'Current: none','Current: '+link('micro-plans',1)).replace(
            'define the first milestone and its acceptance criteria','recorded'))
        save(index, originals[index].replace('FE1 completed | none','FE1 '+status+' | '+link('micro-plans',0)).replace(
            'define the first milestone and its acceptance criteria','recorded',1))
        run('validate')
    for f,original in originals.items():
        save(f,original)
    handoff.unlink()
    assert 'missing' in run('validate',ok=False)
    for seq in ('02','03'):
        save(plan.with_name('FE1-'+seq+'-next.md'),plan.read_text(encoding='utf8').replace('FE1-01','FE1-'+seq).replace('completed','active'))
    assert 'multiple active' in run('validate',ok=False)
with tempfile.TemporaryDirectory(prefix='Planning upgrade ') as temp:
    root = Path(temp)
    run('initialize','--apply')
    p = root/'planning'
    index = p/'README.md'
    version = '<!-- planning:1.1 -->'
    save(index,index.read_text(encoding='utf8').replace(version,''))
    # Older project with an original review template and a customised plan template.
    review_template = p/'reviews/TEMPLATE.md'
    save(review_template, """# {{id}} review

- ID: {{id}}
- Track: {{track}}
- Plan: {{plan-link}}
- Reviewer: {{identity and date}}
- Type: {{self-review or independent}}
- Scope: {{full or phase}}
- Verdict: {{pass, conditional, blocked or rework}}
- Handoff: pending

| Planned action or criterion | Actual result and evidence | Check and outcome |
| --- | --- | --- |
| {{step}} | {{evidence}} | {{result}} |

- Evidence: {{validation commands or methods, environment and linked outputs}}
- Findings: {{deviations, failures, corrections and limitations}}
- Impact: {{decisions, dependencies and affected tracks}}
- Next: {{remaining conditions or exact next action}}
""")
    history = p/'reviews/track-a/A1-01-old-r01.md'
    save(history,'# Legacy review\n\n- Verdict: blocked\n')
    save(p/'micro-plans/TEMPLATE.md','# Local fields\n')
    agent = root/'AGENTS.md'
    save(agent,agent.read_text(encoding='utf8').replace('## Project planning','## Local rules'))
    before = snapshot()
    assert 'Preserve customised' in run('initialize','--upgrade')
    assert snapshot()==before
    run('initialize','--upgrade','--apply')
    after = snapshot()
    assert [f for f in before if before[f]!=after[f]]==[review_template]
    assert version in review_template.read_text(encoding='utf8')
    assert 'Legacy warning' in run('validate')
    run('initialize','--upgrade','--apply')
    assert snapshot()==after
    # A new review still requires an introduction in an upgraded project.
    latest = history.with_name('A1-01-old-r02.md')
    save(latest,'# Revised review\n\n'+version+'\n\n- Verdict: rework\n')
    assert 'missing opening' in run('validate',ok=False)
    save(latest,'# Revised review\n\nThe sample failed again. Recheck its input file.\n\n'+version)
    run('validate')
    for kind in ('reviews','handoffs','micro-plans'):
        doc = p/'maintenance'/kind/'MNT-20260101-01-test.md'
        save(doc,'# Maintenance task\n\n'+version+'\n\n- Status: planned\n')
        assert 'missing opening' in run('validate',ok=False)
        doc.unlink()
print('Planning smoke tests passed')
