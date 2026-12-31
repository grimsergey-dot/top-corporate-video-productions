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
   ('Cities',[('/city-rankings/new-york/','New York City'),('/city-rankings/chicago/','Chicago'),('/city-rankings/washington-dc/','Washington, DC'),('/city-rankings/san-francisco/','San Francisco'),('/city-rankings/boston/','Boston'),('/city-rankings/atlanta/','Atlanta'),('/city-rankings/dallas/','Dallas'),('/city-rankings/san-diego/','San Diego'),('/city-rankings/las-vegas/','Las Vegas'),('/city-rankings/tampa/','Tampa'),('/city-rankings/cincinnati/','Cincinnati'),('/city-rankings/houston/','Houston'),('/city-rankings/orlando/','Orlando'),('/city-rankings/austin/','Austin'),('/city-rankings/kansas-city/','Kansas City'),('/city-rankings/jacksonville/','Jacksonville')]),('Method',[('/city-rankings/methodology/','How we rank cities')])]),
 ('Video examples','/corporate-video-examples/','All corporate video examples',[
   ('By format',[('/corporate-video-examples/explainer-video-examples/','Explainer video examples'),('/corporate-video-examples/motion-graphics-3d-animation-examples/','Motion graphics & 3D animation'),('/corporate-video-examples/ai-video-examples/','AI video examples'),('/corporate-video-examples/testimonial-video-examples/','Testimonial video examples'),('/corporate-video-examples/about-us-video-examples/','About us video examples'),('/corporate-video-examples/company-culture-video-examples/','Company culture video examples'),('/corporate-video-examples/fundraising-video-examples/','Fundraising video examples')]),
   ('By technique',[('/corporate-video-examples/talking-head-video-examples/','Talking head video examples'),('/corporate-video-examples/b-roll-examples/','B-roll examples'),('/corporate-video-examples/color-grading-examples/','Color grading examples'),('/corporate-video-examples/practical-lighting-film/','Practical lighting examples'),('/corporate-video-examples/kinetic-typography-examples/','Kinetic typography examples'),('/corporate-video-examples/infographic-video-examples/','Infographic video examples')])]),
 ('Best videos of 2026','/best-videos/','All top-10 lists',[
   ('Top-10 lists',[('/best-videos/brand-videos-commercials/','Brand videos & commercials'),('/best-videos/explainer-videos/','Explainer videos'),('/best-videos/saas-explainer-videos/','SaaS explainer videos'),('/best-videos/b2b-videos/','B2B videos'),('/best-videos/healthcare-medical-videos/','Healthcare & medical videos'),('/best-videos/2d-animated-videos/','2D animated videos')])]),
 ('B2B video research',series.HUB,'All brand reports',[
   ('Brand reports',series.footer_links()),('Brand commercials',[('/commercials/aws/','AWS commercials'),('/commercials/salesforce/','Salesforce commercials'),('/commercials/ibm/','IBM commercials'),('/commercials/adp/','ADP commercials'),('/commercials/ups/','UPS commercials'),('/commercials/john-deere/','John Deere commercials'),('/commercials/comcast-business/','Comcast Business commercials'),('/commercials/deloitte/','Deloitte commercials')])]),
 ('Video producers','/video-producers/','Video producers near you',[
   ('Producers by city',[('/video-producers/new-york/','New York City'),('/video-producers/chicago/','Chicago'),('/video-producers/washington-dc/','Washington, DC'),('/video-producers/san-francisco/','San Francisco'),('/video-producers/boston/','Boston'),('/video-producers/atlanta/','Atlanta'),('/video-producers/dallas/','Dallas'),('/video-producers/san-diego/','San Diego'),('/video-producers/las-vegas/','Las Vegas'),('/video-producers/tampa/','Tampa'),('/video-producers/cincinnati/','Cincinnati'),('/video-producers/orlando/','Orlando'),('/video-producers/austin/','Austin'),('/video-producers/kansas-city/','Kansas City')])]),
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
# Header menu: four task-based groups + one CTA. Each group = list of columns (heading, [(url,label)], optional (url,label) "all" link).
def CITIES(): return [L for t,hu,ht,subs in WIDE if t=='City rankings' for st,L in subs if st=='Cities'][0]
def MENU():
    rep=series.nav_links(); last=series.live()[-1]
    return [
     ('Find a studio','/',[
       ('National ranking',[('/#shortlist','Top 20 studios of 2026'),('/#also','All qualified studios'),('/scores/','Full scores'),('/methodology/','How we rank')],None),
       ('By industry',[('/industries/healthcare-pharma/','Healthcare & Medical'),('/industries/technology-saas/','B2B Tech & SaaS'),('/industries/manufacturing-industrial/','Manufacturing & Industrial'),('/government-video-production-companies/','Government')],('/industries/','All industries')),
       ('By city',CITIES(),('/city-rankings/','All city rankings')),
       ('Video producers',[('/video-producers/new-york/','NYC producers'),('/video-producers/chicago/','Chicago producers'),('/video-producers/washington-dc/','DC producers'),('/video-producers/san-francisco/','San Francisco producers'),('/video-producers/boston/','Boston producers'),('/video-producers/atlanta/','Atlanta producers'),('/video-producers/dallas/','Dallas producers'),('/video-producers/san-diego/','San Diego producers'),('/video-producers/las-vegas/','Las Vegas producers'),('/video-producers/tampa/','Tampa producers'),('/video-producers/cincinnati/','Cincinnati producers'),('/video-producers/orlando/','Orlando producers'),('/video-producers/austin/','Austin producers'),('/video-producers/kansas-city/','Kansas City producers')],('/video-producers/','Producers near you')),
       ('By video type',[('/video-types/explainer-videos/','Explainer videos'),('/video-types/brand-films-commercials/','Brand films & commercials'),('/video-types/animation-3d/','Animation & 3D'),('/video-types/ai-video/','AI video production')],('/video-types/','All video types')),
     ],None),
     ('Examples','/corporate-video-examples/',[
       ('Best videos of 2026',[('/best-videos/brand-videos-commercials/','Brand videos & commercials'),('/best-videos/explainer-videos/','Explainer videos'),('/best-videos/saas-explainer-videos/','SaaS explainer videos'),('/best-videos/b2b-videos/','B2B videos'),('/best-videos/healthcare-medical-videos/','Healthcare & medical videos'),('/best-videos/2d-animated-videos/','2D animated videos')],('/best-videos/','All top-10 lists')),
       ('Examples by format',[('/corporate-video-examples/explainer-video-examples/','Explainer videos'),('/corporate-video-examples/motion-graphics-3d-animation-examples/','Motion graphics & 3D'),('/corporate-video-examples/testimonial-video-examples/','Testimonial videos'),('/corporate-video-examples/about-us-video-examples/','About us videos'),('/corporate-video-examples/company-culture-video-examples/','Company culture videos'),('/corporate-video-examples/ai-video-examples/','AI videos')],('/corporate-video-examples/','All 13 example collections')),
       ('Brand commercials',[(u,t.replace(' commercials','')) for u,t in [x for t_,hu,ht,subs in WIDE if t_=='B2B video research' for st,L in subs if st=='Brand commercials' for x in L]],None),
     ],None),
     ('Pricing & planning','/corporate-video-prices/',[
       ('Prices',[('/corporate-video-prices/','Corporate video prices'),('/corporate-video-prices/explainer-video-cost/','Explainer video cost'),('/corporate-video-prices/animated-video-production-cost/','Animated video cost'),('/corporate-video-prices/commercial-video-production-cost/','Commercial & brand film cost'),('/corporate-video-prices/government-video-contracts/','Government video contracts')],None),
       ('Planning & templates',[('/how-long-does-video-production-take/','How long production takes'),('/video-brief-template/','Video brief template'),('/animation-brief-template/','Animation brief template'),('/video-production-rfp-template/','RFP template'),('/video-storyboard-template/','Storyboard template'),('/video-script-timer/','Script timer')],('/tools/','All tools')),
     ],('Ready to brief studios?','Describe your video once and send it to the studios you pick.','/video-brief-template/','Write a brief')),
     ('Research','/research/',[
       ('B2B video strategy reports',[(u,t.replace(' video strategy','')) for u,t in rep],(series.HUB,'All brand reports')),
       ('Guides',[('/guides/b2b-video-marketing/','B2B video marketing'),('/guides/saas-video-marketing/','SaaS video marketing'),('/guides/healthcare-video-marketing/','Healthcare video marketing')],None),
       ('About the data',[('/methodology/','Methodology'),('/methodology/#video-analysis','How we analyze videos'),('/city-rankings/methodology/','How we rank cities')],None),
     ],('Latest report',last[1]+' — '+last[3].lower()+'. A year of its video, what it promotes and what B2B marketers can copy.',series.url(last[2]),'Read the report')),
    ]
def nav():
    out=['<nav class="nav" aria-label="Main">']
    for i,(name,hub,cols,card) in enumerate(MENU()):
        h=''.join('<div class="mm-c"><div class="mm-h">%s</div>%s%s</div>'%(E(t),links(L),('<a class="mm-all" href="%s">%s →</a>'%(al[0],E(al[1])) if al else '')) for t,L,al in cols)
        if card: h+='<div class="mm-card"><div class="mm-h">%s</div><p>%s</p><a class="btn btn-dark btn-sm" href="%s">%s</a></div>'%(E(card[0]),E(card[1]),card[2],E(card[3]))
        n=len(cols)+(1 if card else 0)
        out.append('    <div class="dd mega"><a class="navlink" href="%s">%s <span aria-hidden="true">▾</span></a><div class="dd-menu mm mm%d">%s</div></div>'%(hub,E(name),n,h))
    out.append('    <a class="btn btn-dark btn-sm" href="/video-brief-template/">Write a brief</a>\n  </nav>')
    return '\n'.join(out)
def mnav():
    out=['<nav id="mnav" class="mnav" aria-label="Mobile"><div class="mnav-in">']
    for name,hub,cols,card in MENU():
        inner=''.join('<div class="mgrp">%s</div>%s%s'%(E(t),''.join('<a class="sub" href="%s">%s</a>'%(u,E(l)) for u,l in L),('<a class="sub mm-all" href="%s">%s →</a>'%(al[0],E(al[1])) if al else '')) for t,L,al in cols)
        out.append('  <details class="mdd"><summary>%s</summary><div class="mdd-in">%s</div></details>'%(E(name),inner))
    out.append('  <a class="btn btn-dark mcta" href="/video-brief-template/">Write a brief</a>')
    out.append('  <a href="/feedback/">Contact &amp; corrections</a>\n</div></nav>')
    return '\n'.join(out)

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
