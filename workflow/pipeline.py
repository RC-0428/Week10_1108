from pathlib import Path
import json,re,datetime,sys,subprocess,shutil
p=Path(__file__).resolve().parents[1]
lesson=json.loads((p/'slides/lesson.json').read_text())
index=(p/'wiki/index.md').read_text(); events=[]
def event(node,errors):
 events.append(dict(node=node,errors=errors,passed=not errors))
def query():
 errors=[]; mapping=[]
 for i,row in enumerate(lesson,1):
  refs=[]
  for key in row[3].split(','):
   rel=f'concepts/{key}.md'; f=p/'wiki'/rel
   if rel not in index or not f.exists(): errors.append(f'{i}: {rel}');continue
   refs.append(dict(page=rel,sources=sorted(set(re.findall(r'\[S\d\d\]',f.read_text())))))
  mapping.append(dict(slide=i,refs=refs))
 return errors,mapping
def validate():
 errors=[]
 for i,r in enumerate(lesson,1):
  if len(r)!=5 or not all(r): errors.append(f'{i}: missing fields')
 return errors
version=sys.argv[1] if len(sys.argv)>1 else 'v2'
errors,mapping=query();event('Wiki Retriever',errors)
if not errors:
 if version=='v2':
  event('Content Validator (before render)',validate())
  event('Environment Preflight', [] if shutil.which('node') else ['Node unavailable'])
 if not any(not e['passed'] for e in events):
  (p/'slides/lesson.js').write_text('const LESSON = '+json.dumps(lesson,ensure_ascii=False)+';\n',encoding='utf-8');event('HTML Generator',[])
  (p/'slides/slide_sources.json').write_text(json.dumps(mapping,ensure_ascii=False,indent=2),encoding='utf-8')
  if version=='v1':event('Content Validator (after render)',validate())
report=dict(version=version,time=datetime.datetime.now(datetime.timezone.utc).isoformat(),events=events,scope='index lookup, source mapping, required fields, JS data generation; semantic review by assistant separately')
(p/'logs'/f'pipeline_{version}.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(report,ensure_ascii=False))
