from pathlib import Path
import re,json,hashlib,datetime
p=Path(__file__).resolve().parents[1]; pages=list((p/'wiki').rglob('*.md')); errors=[]; links=0; incoming=set()
for f in pages:
 for target in re.findall(r'\]\(([^)]+)\)',f.read_text(encoding='utf-8')):
  if '://' in target: continue
  links+=1; dest=(f.parent/target).resolve(); incoming.add(dest)
  if not dest.is_file(): errors.append(f'{f.name}: {target}')
for f in pages:
 if f.name!='index.md' and f.resolve() not in incoming: errors.append('orphan: '+f.name)
manifest=json.loads((p/'raw/sources.json').read_text(encoding='utf-8'))
for s in manifest:
 if hashlib.sha256((p/'raw'/ (s['id']+'.md')).read_bytes()).hexdigest()!=s['sha256']: errors.append('hash: '+s['id'])
for f in (p/'wiki/concepts').glob('*.md'):
 if not re.search(r'\[S\d\d\]',f.read_text(encoding='utf-8')): errors.append('missing source: '+f.name)
r=dict(time=datetime.datetime.now(datetime.timezone.utc).isoformat(),pages=len(pages),local_links=links,sources=len(manifest),errors=errors,passed=not errors,scope='local links, incoming links, evidence hashes, concept citations; not semantic or remote URL validation')
with (p/'logs/lint_report.json').open('w',encoding='utf-8') as f: json.dump(r,f,ensure_ascii=False,indent=2)
with (p/'wiki/log.md').open('a',encoding='utf-8') as f: f.write('\n## ['+r['time']+'] lint | '+('PASS' if not errors else 'FAIL')+'\n'+str(len(errors))+' errors\n')
print(json.dumps(r,ensure_ascii=False)); raise SystemExit(bool(errors))
