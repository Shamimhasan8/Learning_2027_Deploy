"""Render GitHub lessons from the checked-in course data. Python 3.10+."""
import json,sys,datetime as dt, re
from pathlib import Path
import subprocess
root=Path(__file__).resolve().parent
d=json.loads((root/'data/course.json').read_text())
labs=json.loads((root/'data/examples.json').read_text())
weeks=d['weeks']
sources={x['id']:x for x in d['sources']}
def emit(path,parts):
    target=root/path
    value='\n\n'.join(parts)+'\n'
    if '--check' in sys.argv:
        assert target.read_text()==value,path
    else:
        target.parent.mkdir(exist_ok=True)
        target.write_text(value)
def quiz(p):
    return f"{p['q']}\n\n<details><summary>Check your reasoning</summary>\n\n{p['a']}\n\n</details>"
def ref(k):
    s=sources[k]
    return f"- [{s['title']}]({s['url']}) — {s['use']}"
def page(i):
    return f'W{i:02}.md'
figures=json.loads(subprocess.check_output(['node','-e',"global.window={};require('./labs/diagrams.js');console.log(JSON.stringify(Object.fromEntries(Object.entries(window.DIAGRAMS).map(([n,f])=>[n,f()]))))"],cwd=root))
index=['# 2027 study calendar','[Start here](README.md)  /  [Assessments](assessments.md)  /  [Sources](sources.md)']
for w in weeks:
    i=w['week']
    a=d['areas'][w['area']-1]
    if i%13==1:index.append('## Quarter '+str(i//13+1))
    index.append(f"- [{i:02}. {w['title']}](weeks/{page(i)}) — {w['lessons'][0]['date']} to {w['lessons'][-1]['date']}  \n  {a['short']}")
    nav=' / '.join(([f'[Previous]({page(i-1)})'] if i>1 else [])+['[Calendar](../calendar.md)','[Tests](../assessments.md)']+([f'[Next]({page(i+1)})'] if i<52 else []))
    v=w['visual']
    p=[nav,f"# Week {i}. {w['title']}",a['name'],f"**{w['question']}**",w['exercise'],' → '.join(v['nodes']),v['caption'],w['bn'],'**Thursday project**  '+w['project']]
    if str(i) in figures:
        svg,caption=figures[str(i)]
        svg=svg.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" width="620" height="270" font-family="Arial,sans-serif" font-size="13" style="background:white" ')
        for k,c in dict(ink='#233B50',inverse='#FFFFFF',line='#ADBFC9',muted='#466275',paper='#FFFFFF',soft='#EAF2F6').items():
            svg=svg.replace('var(--'+k+')',c)
        svg=re.sub(r'&(?!amp;|gt;|lt;|quot;|apos;)', '&amp;',svg)
        emit(f'figures/{i}.svg',[svg])
        p+=[f"![{w['title']}](../figures/{i}.svg)",caption]
    if i==52:p+=['[Read the case and eight prompts before starting](../assessments.md#decision)']
    if i==49:p+=['[Use the math final on Tuesday through Thursday](../assessments.md#math)']
    for l in w['lessons']:
        date=dt.date.fromisoformat(l['date'])
        p+=[f"## {l['id']}  {date:%A %d %B}",f"### {l['title']}",l['bn']]
        if l['focus']:p+=['**Schedule adjustment**  '+l['focus']]
        r=', '.join(l['recall'])
        p+=['**10 min. Recall**  '+('Explain the key idea from '+r+' without notes. Check one error.' if r else 'Predict what you will remember tomorrow and why.')+(' Keep trial words sealed until their test.' if i==1 else ''),'**20 min. Understand**  '+l['concept'],'**Example**  '+l['example'],'**25 min. Practice**  Attempt before checking. Use scheduled tests first.']
        if l['faded']:p+=[quiz(l['faded'])]
        p.extend(map(quiz,l['practice']))
        p+=['**25 min. Apply**  '+l['apply'],'**10 min. Correct**  Record a result, the most important error or limitation and one way to test it again.']
        if l['day']==6:p+=['Include the five checks below in practice. In week 49 use the correction block for them.']
    runs=[x for x in labs if x[0]==i]
    if runs:
        p+=['## Lab',runs[0][1],runs[0][5].replace('\n','  \n'),'Predict the change, then compare. Run from the repository root with Node.js.']
        for _,_,args,out,summary,_ in runs:
            p+=[f'`node lab.cjs {i} {args}`','<details><summary>See result</summary>\n\n'+out+'\n\n'+summary+'\n\n</details>']
    p+=['## Weekly check',*map(quiz,w['assessment']),'## Question 5. Transfer',quiz(dict(q=w['challenge'],a=w['check'])),'## Reading',*map(ref,w['sources']),nav]
    emit('weeks/'+page(i),p)
emit('calendar.md',index)
p=['# Assessments','[Calendar](calendar.md)']
for mode,title in [('baseline','Baseline'),('final','Transfer')]:
    p+=['## '+title,'Use four questions per day. Record your reasoning and correct errors after the attempt. Compare similar skills across tests. The questions differ in difficulty.']
    for i,x in enumerate(d['diagnostic'],1):p+=[f"### {i}. "+d['areas'][x['area']-1]['short'],quiz(x[mode])]
p+=['## Math','Week 49. Solve five per day, Tuesday through Thursday. Explain your units and one assumption.']
for i,(q,a,w) in enumerate(d['mathFinal'],1):p+=[f'### Problem {i}',quiz(dict(q=q,a=a)),f'[Review week {w}](weeks/{page(w)})']
p+=['## Decision','Week 52. Fictional case. Use your own evidence when possible.',*d['case'],'### Eight evidence fields']
for title,task,w in d['lenses']:p+=[f'**{title}**  {task} [Review](weeks/{page(w)})']
p+=[d['model'][-1],'<details><summary>Compare after defending your decision</summary>',*d['model'][:-1],'</details>']
emit('assessments.md',p)
emit('sources.md',['# Reading list','Each week identifies its own readings. The schedule, exercises and time split are design choices.',*map(ref,sources)])
p=['# Optional lessons','These do not add required hours. Select one to repair a specific gap.']
for x in d['extensions']:p+=['## '+x['title'],x['concept'],quiz(x),*map(ref,x['sources'])]
emit('optional.md',p)
