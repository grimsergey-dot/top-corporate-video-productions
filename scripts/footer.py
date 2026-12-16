"""Single source for the site footer. Run: python3 scripts/footer.py
Replaces <footer class="ftr">…</footer> in every .html page and checks that every
sitemap URL is linked from the footer (or listed in NOT_IN_FOOTER)."""
import glob,re,os,sys,html
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,'scripts','research-report'))
import series
E=html.escape
G=[
 ('Ranking',[('/','Top 20 studios of 2026'),('/#also','All qualified studios'),('/scores/','Full scores'),('/industries/','By industry'),('/industries/healthcare-pharma/','Healthcare & Medical'),('/industries/technology-saas/','B2B Tech & SaaS'),('/industries/manufacturing-industrial/','Manufacturing & Industrial'),('/government-video-production-companies/','Government video companies')]),
 ('Video types',[('/video-types/','All video types'),('/video-types/explainer-videos/','Explainer Videos'),('/video-types/brand-films-commercials/','Brand Films & Commercials'),('/video-types/animation-3d/','Animation & 3D'),('/video-types/ai-video/','AI Video Production')]),
 ('Prices & timing',[('/corporate-video-prices/','Corporate video prices'),('/corporate-video-prices/explainer-video-cost/','Explainer video cost'),('/corporate-video-prices/animated-video-production-cost/','Animated video cost'),('/corporate-video-prices/commercial-video-production-cost/','Commercial & brand film cost'),('/corporate-video-prices/government-video-contracts/','Government video contracts'),('/how-long-does-video-production-take/','How long video production takes')]),
 ('Tools',[('/tools/','All tools'),('/video-script-timer/','Video script timer'),('/video-storyboard-template/','Video storyboard template'),('/video-brief-template/','Video brief template'),('/animation-brief-template/','Animation brief template'),('/video-production-rfp-template/','Video production RFP template')]),
 ('Guides',[('/guides/b2b-video-marketing/','B2B video marketing'),('/guides/saas-video-marketing/','SaaS video marketing'),('/guides/healthcare-video-marketing/','Healthcare video marketing')]),
 ('About',[('/methodology/','Methodology'),('/methodology/#video-analysis','How we analyze videos'),('/feedback/','Suggest a correction'),('/feedback/','Nominate a studio'),('/feedback/','Contact'),('/privacy/','Privacy policy')]),
]
WIDE=[
 ('City rankings','/city-rankings/','All city rankings',[
   ('Cities',[('/city-rankings/new-york/','New York City'),('/city-rankings/chicago/','Chicago'),('/city-rankings/washington-dc/','Washington, DC'),('/city-rankings/san-francisco/','San Francisco'),('/city-rankings/boston/','Boston'),('/city-rankings/atlanta/','Atlanta')]),('Method',[('/city-rankings/methodology/','How we rank cities')])]),
 ('Video examples','/corporate-video-examples/','All corporate video examples',[
   ('By format',[('/corporate-video-examples/explainer-video-examples/','Explainer video examples'),('/corporate-video-examples/motion-graphics-3d-animation-examples/','Motion graphics & 3D animation'),('/corporate-video-examples/ai-video-examples/','AI video examples'),('/corporate-video-examples/testimonial-video-examples/','Testimonial video examples'),('/corporate-video-examples/about-us-video-examples/','About us video examples'),('/corporate-video-examples/company-culture-video-examples/','Company culture video examples'),('/corporate-video-examples/fundraising-video-examples/','Fundraising video examples')]),
   ('By technique',[('/corporate-video-examples/talking-head-video-examples/','Talking head video examples'),('/corporate-video-examples/b-roll-examples/','B-roll examples'),('/corporate-video-examples/color-grading-examples/','Color grading examples'),('/corporate-video-examples/practical-lighting-film/','Practical lighting examples'),('/corporate-video-examples/kinetic-typography-examples/','Kinetic typography examples'),('/corporate-video-examples/infographic-video-examples/','Infographic video examples')])]),
 ('Best videos of 2026','/best-videos/','All top-10 lists',[
   ('Top-10 lists',[('/best-videos/brand-videos-commercials/','Brand videos & commercials'),('/best-videos/explainer-videos/','Explainer videos'),('/best-videos/saas-explainer-videos/','SaaS explainer videos'),('/best-videos/b2b-videos/','B2B videos'),('/best-videos/healthcare-medical-videos/','Healthcare & medical videos'),('/best-videos/2d-animated-videos/','2D animated videos')])]),
 ('B2B video research',series.HUB,'All brand reports',[
   ('Brand reports',series.footer_links()),('Brand commercials',[('/commercials/aws/','AWS commercials'),('/commercials/salesforce/','Salesforce commercials'),('/commercials/ibm/','IBM commercials'),('/commercials/adp/','ADP commercials'),('/commercials/ups/','UPS commercials'),('/commercials/john-deere/','John Deere commercials'),('/commercials/comcast-business/','Comcast Business commercials')])]),
]
NOT_IN_FOOTER={'/brief/','/my-brief/','/b/','/feedback/'}  # utility pages; /feedback/ is linked via About anchors

def links(L): return ''.join('<a href="%s">%s</a>'%(u,E(t)) for u,t in L)
def grp(title,inner,cls='ftr-g'):
    return '<details class="%s" open><summary><h4>%s</h4></summary><div class="ftr-l">%s</div></details>'%(cls,E(title),inner)

def footer():
    top=''.join(grp(t,links(L)) for t,L in G)
    wide=''.join(grp(t,'<a class="ftr-all" href="%s">%s →</a><div class="ftr-cols">%s</div>'%(hu,E(ht),''.join('<div><h5>%s</h5>%s</div>'%(E(st),links(L)) for st,L in subs)),'ftr-g ftr-wide') for t,hu,ht,subs in WIDE)
    return ('<footer class="ftr">\n  <div class="ftr-in">\n    <div class="ftr-brand">\n      <div class="disp" style="font-size:26px;font-weight:600;line-height:1.2;color:#fff">Top Corporate Video Productions</div>\n'
     '      <p style="margin:16px 0 0;font-size:15px;line-height:1.6;color:#CFC4FF">2026 edition · data as of November 2026 · updated annually.<br>176 studios reviewed, 107 qualified, 20 ranked.</p>\n'
     '      <a href="/methodology/" style="margin-top:14px;display:inline-block">How we rank →</a>\n    </div>\n    '+top+'\n  </div>\n'
     '  <div class="ftr-in2">'+wide+'</div>\n'
     '  <div class="ftr-b"><span>Published by Lava Media, which is ranked #3 under the same criteria as every other studio. No studio paid to be listed.</span><span>Spot a factual error? <a href="/feedback/" style="display:inline;color:#fff;text-decoration:underline">Send us the public source</a> — we correct facts, never scores on request.</span></div>\n</footer>')

TOOLS=[('/video-script-timer/','Video script timer'),('/video-storyboard-template/','Video storyboard template'),('/video-brief-template/','Video brief template'),('/animation-brief-template/','Animation brief template'),('/video-production-rfp-template/','Video production RFP template'),('/tools/','All tools')]
def nav():
    return ('<nav class="nav" aria-label="Main">\n'
     '    <a class="navlink" href="/#shortlist">Top 20</a>\n'
     '    <div class="dd"><a class="navlink" href="/industries/">Industries ▾</a><div class="dd-menu"><a href="/industries/healthcare-pharma/">Healthcare &amp; Medical</a><a href="/industries/technology-saas/">B2B Tech &amp; SaaS</a><a href="/industries/manufacturing-industrial/">Manufacturing &amp; Industrial</a></div></div>\n'
     '    <div class="dd"><a class="navlink" href="/video-types/">Video types ▾</a><div class="dd-menu"><a href="/video-types/explainer-videos/">Explainer Videos</a><a href="/video-types/brand-films-commercials/">Brand Films &amp; Commercials</a><a href="/video-types/animation-3d/">Animation &amp; 3D</a><a href="/video-types/ai-video/">AI Video Production</a></div></div>\n'
     '    <a class="navlink" href="/best-videos/">Best videos</a>\n'
     '    <div class="dd"><a class="navlink" href="/research/">Research ▾</a><div class="dd-menu">'+links(series.nav_links()+[(series.HUB,'All brand reports')])+'</div></div>\n'
     '    <a class="navlink" href="/corporate-video-prices/">Prices</a>\n'
     '    <div class="dd"><a class="navlink" href="/tools/">Tools ▾</a><div class="dd-menu">'+links(TOOLS)+'</div></div>\n'
     '    <a class="navlink" href="/video-brief-template/">Write a brief</a>\n'
     '    <a class="btn btn-dark btn-sm" href="/methodology/">Methodology</a>\n  </nav>')
def mnav():
    return ('<nav id="mnav" class="mnav" aria-label="Mobile"><div class="mnav-in">\n'
     '  <a href="/#shortlist">Top 20</a>\n'
     '  <div class="mgrp">Industries</div><a class="sub" href="/industries/healthcare-pharma/">Healthcare &amp; Medical</a><a class="sub" href="/industries/technology-saas/">B2B Tech &amp; SaaS</a><a class="sub" href="/industries/manufacturing-industrial/">Manufacturing &amp; Industrial</a>\n'
     '  <div class="mgrp">Video types</div><a class="sub" href="/video-types/explainer-videos/">Explainer Videos</a><a class="sub" href="/video-types/brand-films-commercials/">Brand Films &amp; Commercials</a><a class="sub" href="/video-types/animation-3d/">Animation &amp; 3D</a><a class="sub" href="/video-types/ai-video/">AI Video Production</a>\n'
     '  <div class="mgrp">Tools</div>'+''.join('<a class="sub" href="%s">%s</a>'%(u,E(t)) for u,t in TOOLS)+'\n'
     '  <div class="mgrp">B2B video research</div>'+''.join('<a class="sub" href="%s">%s</a>'%(u,E(t)) for u,t in series.nav_links()+[(series.HUB,'All brand reports')])+'\n'
     '  <a href="/best-videos/">Best videos of 2026</a>\n'
     '  <a href="/corporate-video-prices/">Corporate video prices</a>\n'
     '  <a href="/video-brief-template/">Write a video brief</a>\n'
     '  <a href="/methodology/">Methodology</a>\n'
     '  <a href="/feedback/">Feedback</a>\n</div></nav>')

def all_urls():
    out=set(u.split('#')[0] for _,L in G for u,_ in L)
    for _,hu,_,subs in WIDE:
        out.add(hu); out.update(u for _,L in subs for u,_ in L)
    return out

if __name__=='__main__':
    F=footer(); n=0
    for f in glob.glob(ROOT+'/**/*.html',recursive=True):
        h=open(f).read(); a=h.find('<footer class="ftr">'); b=h.find('</footer>',a)
        if a<0: continue
        h2=h[:a]+F+h[b+9:]
        x=h2.find('<nav class="nav" aria-label="Main">')
        if x>=0: y=h2.find('</nav>',x)+6; h2=h2[:x]+nav()+h2[y:]
        x=h2.find('<nav id="mnav"')
        if x>=0: y=h2.find('</nav>',x)+6; h2=h2[:x]+mnav()+h2[y:]
        if h2!=h: open(f,'w').write(h2); n+=1
    sm=open(ROOT+'/sitemap.xml').read()
    paths=set(re.sub(r'^https://topcorporatevideoproduction\.com','',u) for u in re.findall(r'<loc>([^<]+)</loc>',sm))
    miss=sorted(p for p in paths if p not in all_urls() and p not in NOT_IN_FOOTER)
    pages=set('/'+os.path.relpath(os.path.dirname(f),ROOT).replace('.','')+'/' for f in glob.glob(ROOT+'/**/index.html',recursive=True))
    pages={p.replace('//','/') for p in pages}
    nosm=sorted(p for p in pages if p not in paths and p not in NOT_IN_FOOTER)
    print('footer replaced in',n,'pages')
    print('sitemap URLs missing from footer:',miss or 'none')
    print('pages missing from sitemap:',nosm or 'none')
    if miss: sys.exit(1)
