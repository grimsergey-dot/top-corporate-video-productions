# Tiles phone/tablet viewport screenshots of chosen selectors into contact sheets: shotm.py <width> <per_sheet> sel[@i] ...
import os,sys,subprocess,time
from playwright.sync_api import sync_playwright
from PIL import Image
W=int(sys.argv[1]); N=int(sys.argv[2]); targets=sys.argv[3:]; H=844 if W<600 else 1000
srv=subprocess.Popen(['python3','-m','http.server','8765','-d','/tmp/site'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
css=''.join("@font-face{font-family:'Unbounded';font-weight:%s;src:url(http://localhost:8765/fonts/unbounded-latin-%s-normal.woff2) format('woff2')}"%(w,w) for w in (300,400,500,600,700))
try:
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=b.new_page(viewport={'width':W,'height':H})
        pg.route('**/fonts.googleapis.com/**',lambda r:r.fulfill(status=200,content_type='text/css',body=css))
        pg.route('**/i.ytimg.com/**',lambda r:r.abort()); pg.route('**/googletagmanager.com/**',lambda r:r.abort())
        pg.goto('http://localhost:8765/research/'+os.environ.get('SLUG','aws-video-marketing-strategy')+'/',wait_until='load'); pg.wait_for_timeout(1200)
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        print('height',pg.evaluate('document.documentElement.scrollHeight'),'sw',pg.evaluate('document.documentElement.scrollWidth'))
        ims=[]
        for t in targets:
            sel,_,idx=t.partition('@'); idx=int(idx or 0)
            y=pg.evaluate("([s,i])=>{var e=document.querySelectorAll(s)[i];return e?Math.round(e.getBoundingClientRect().top+scrollY-70):-1}",[sel,idx])
            pg.evaluate("y=>scrollTo(0,y)",y); pg.wait_for_timeout(350)
            pg.screenshot(path='/tmp/_m.png'); ims.append(Image.open('/tmp/_m.png').convert('RGB'))
        b.close()
    for k in range(0,len(ims),N):
        g=ims[k:k+N]; s=Image.new('RGB',(sum(i.width for i in g)+8*(len(g)-1),H),'#888'); x=0
        for i in g: s.paste(i,(x,0)); x+=i.width+8
        if s.width>1600: s=s.resize((1600,round(1600*s.height/s.width)))
        s.save(f'/tmp/m{k//N}.jpg',quality=70)
finally: srv.terminate()
