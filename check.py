from pathlib import Path
import re,sys,json,datetime,subprocess,zipfile,xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1]
def run(*args):return subprocess.check_output(args,cwd=root)
run(sys.executable,'build.py','--check')
run('node','tests/numeric.cjs')
for svg in (root/'figures').glob('*.svg'): ET.parse(svg)
d=json.loads((root/'data/course.json').read_text())
w=d['weeks'];a=d['areas'];l=[t for r in w for t in r['lessons']]
dates=[datetime.date(2027,1,1)+datetime.timedelta(days=i) for i in range(365)]
assert [t['date'] for t in l]==[str(x) for x in dates if x.weekday()!=4]
assert [sum(r['area']==x['id'] for r in w) for x in a]==[10,8,8,8,6,5,4,3]
assert len(w)==52 and len(l)==312 and len(d['diagnostic'])==16
sources={x['id'] for x in d['sources']}
assert len(sources)==len(d['sources'])
assert all(x['url'].startswith('https://') or x['url'].startswith('http://') for x in d['sources'])
assert len(d['mathFinal'])==15 and len(d['lenses'])==8
assert all(sum(x['area']==i for x in d['extensions'])==6 for i in range(1,9))
assert all(x['q'] and x['a'] and set(x['sources'])<=sources for x in d['extensions'])
assert sum(len(x['practice']) for x in l)==492
seen=set()
bank=[('Baseline '+str(i),x['baseline']) for i,x in enumerate(d['diagnostic'],1)]
for n,r in enumerate(w,1):
 assert r['week']==n and len(r['lessons'])==6 and len(r['assessment'])==4
 assert r['project'] and r['sources'] and set(r['sources'])<=sources
 for i,x in enumerate(r['lessons'],1):
  assert x['id']==f'W{n:02}-D{i:02}' and set(x['recall'])<=seen
  seen.add(x['id'])
  assert all(x[k] for k in ['title','bn','concept','example','practice','apply'])
  if x['faded']:bank.append((x['id']+' guide',x['faded']))
  bank.extend((x['id']+' Q'+str(j),p) for j,p in enumerate(x['practice'],1))
 bank.extend((f'W{n:02} Quiz {j}',p) for j,p in enumerate(r['assessment']+[dict(q=r['challenge'],a=r['check'])],1))
bank.extend((f'Math {i}',dict(q=q,a=a)) for i,(q,a,_) in enumerate(d['mathFinal'],1))
bank.extend(('Transfer '+str(i),x['final']) for i,x in enumerate(d['diagnostic'],1))
assert len(bank)==len(set(k for k,_ in bank))==859
assert all(x['q'] and x['a'] for k,x in bank)
for p in root.rglob('*.md'):
 for href in re.findall(r'\]\(([^)]+)\)',p.read_text()):
  if not href.startswith(('https:', 'http:', '#')):assert (p.parent/href.split('#')[0]).is_file(),(p,href)
examples=json.loads(run('node','examples.cjs'))
assert examples==json.loads((root/'data/examples.json').read_text())
assert len({x[0] for x in examples})==22
assert 'Mean = 12,' in run('node','lab.cjs','10').decode()
assert 'Binary Brier = 0.26' in run('node','lab.cjs','49').decode()
assert 'True flags = 8' in run('node','lab.cjs','19').decode()
with zipfile.ZipFile(root/'Learning_2027.xlsx') as z:
 assert z.testzip()==None
 def xml(k):return ET.fromstring(z.read('xl/'+k+'.xml'))
 strings=[''.join(t.itertext()) for t in xml('sharedStrings')]
 def read(i):
  tree=xml(f'worksheets/sheet{i}')
  assert not tree.findall('.//{*}c[@t="e"]')
  return {x.get('r'):strings[int(x.findtext('{*}v'))] if x.get('t')=='s' else x.findtext('{*}v') for x in tree.findall('.//{*}c')}
 h,log,weekly,lessons,questions,answers,defense,optional,ex,fc=map(read,range(1,11))
 assert [float(h[k+'14']) for k in 'CDEF']==[52,312,468,0]
 for i,x in enumerate(l,6):
  assert log[f'B{i}']==x['id'] and log[f'E{i}']==x['title'] and log[f'C{i}']=='Open'
  assert log[f"D{i}"]==x["date"]+"T00:00:00.000Z" or float(log[f"D{i}"])==(datetime.date.fromisoformat(x['date'])-datetime.date(1899,12,30)).days
  assert [lessons[k+str(i)] for k in 'BCDEF']==[x[k] for k in ['id','bn','concept','example','apply']]
  assert not log.get(f'F{i}')
 for i,r in enumerate(w,6):assert weekly[f'E{i}']==r['project']
 for i,(k,p) in enumerate(bank,6):
  assert questions[f'B{i}']==answers[f'B{i}']==k
  assert questions[f'C{i}']==p['q'] and answers[f'C{i}']==p['a'],k
 for i,x in enumerate(d['extensions'],6):assert optional[f'D{i}']==x['concept']
 for i,x in enumerate(d['lenses'],9):assert defense[f'C{i}']==x[1]
 for i,x in enumerate(examples,6):assert ex[f'F{i}']==x[3]
print('Passed: 52 weeks, 312 dated sessions, 859 keyed items, 48 optional lessons, 22 labs, 8 defense prompts, Markdown and workbook agreement.')
