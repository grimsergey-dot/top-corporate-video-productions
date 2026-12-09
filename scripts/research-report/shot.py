import os,sys,subprocess,time
from playwright.sync_api import sync_playwright
from PIL import Image
W=int(sys.argv[1]); targets=sys.argv[2:]
srv=subprocess.Popen(['python3','-m','http.server','8765','-d','/tmp/site'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
css=''.join("@font-face{font-family:'Unbounded';font-weight:%s;src:url(http://localhost:8765/fonts/unbounded-latin-%s-normal.woff2) format('woff2')}"%(w,w) for w in (300,400,500,600,700))
try:
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=b.new_page(viewport={'width':W,'height':900})
        pg.route('**/fonts.googleapis.com/**',lambda r:r.fulfill(status=200,content_type='text/css',body=css))
        pg.route('**/i.ytimg.com/**',lambda r:r.abort()); pg.route('**/googletagmanager.com/**',lambda r:r.abort())
        pg.goto('http://localhost:8765/research/'+os.environ.get('SLUG','aws-video-marketing-strategy')+'/',wait_until='load'); pg.wait_for_timeout(1200)
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        print('height',pg.evaluate('document.documentElement.scrollHeight'),'sw',pg.evaluate('document.documentElement.scrollWidth'))
        for k,t in enumerate(targets):
            sel,_,idx=t.partition('@'); idx=int(idx or 0)
            y=pg.evaluate("([s,i])=>{var e=document.querySelectorAll(s)[i];return e?Math.round(e.getBoundingClientRect().top+scrollY-150):-1}",[sel,idx])
            pg.evaluate("y=>scrollTo(0,y)",y); pg.wait_for_timeout(500)
            f=f'/tmp/s{k}.jpg'; pg.screenshot(path=f,type='jpeg',quality=72)
            i=Image.open(f); i.resize((1080,round(1080*i.height/i.width))).save(f,quality=72)
        b.close()
finally: srv.terminate()
