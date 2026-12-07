from pathlib import Path
from playwright.sync_api import sync_playwright
import json,sys,datetime,threading,functools,os
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
p=Path(__file__).resolve().parents[1]; results=[]
def check(name,ok):results.append(dict(test=name,passed=bool(ok)))
server=ThreadingHTTPServer(("127.0.0.1",0),functools.partial(SimpleHTTPRequestHandler,directory=str(p)))
threading.Thread(target=server.serve_forever,daemon=True).start()
url=f"http://127.0.0.1:{server.server_port}"
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or ('/usr/bin/chromium' if Path('/usr/bin/chromium').exists() else None),args=['--no-sandbox']); page=b.new_page(viewport={'width':1280,'height':800}); errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto(url+'/slides/index.html');check('first slide',page.locator('#progress').inner_text()=='1 / 22');page.click('#next');check('next',page.locator('#progress').inner_text()=='2 / 22');page.click('#prev');check('prev',page.locator('#progress').inner_text()=='1 / 22');
 for i in range(22):
  page.select_option('#jump',str(i));check(f'slide {i+1} source links',all((p/x.replace(url+'/','')).exists() for x in page.locator('.sources a').evaluate_all('(els)=>els.map(e=>e.href)')));check(f'slide {i+1} horizontal fit',page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
 page.select_option('#jump','6');page.locator('#H').fill('120');check('HSL update','120' in page.locator('#value').inner_text());page.select_option('#jump','7');page.locator('#R').fill('255');check('RGB update','255' in page.locator('#value').inner_text());page.select_option('#jump','12');page.select_option('#mode','5');check('four palette colors',page.locator('#palette .swatches>div').count()==4);page.select_option('#jump','19');page.locator('#fg').fill('#000000');check('black white 21:1','21.00' in page.locator('#result').inner_text());page.locator('#fg').fill('#ffffff');check('white white 1:1','1.00' in page.locator('#result').inner_text());page.select_option('#jump','20');page.click('#grade');check('incomplete quiz feedback','完成' in page.locator('#score').inner_text());
 for i in range(3):page.locator(f'input[name=q{i}][value="1"]').check()
 page.click('#grade');check('quiz score','3/3' in page.locator('#score').inner_text());page.set_viewport_size({'width':390,'height':844});
 for i in range(22):page.select_option('#jump',str(i));check(f'mobile slide {i+1} fit',page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
 check('no JS errors',not errors);b.close()
report=dict(time=datetime.datetime.now(datetime.timezone.utc).isoformat(),results=results,errors=errors,passed=sum(x['passed'] for x in results),failed=sum(not x['passed'] for x in results));(p/'logs'/('browser_'+(sys.argv[1] if len(sys.argv)>1 else 'v2')+'.json')).write_text(json.dumps(report,ensure_ascii=False,indent=2));print(report['passed'],report['failed'],[x for x in results if not x['passed']])
