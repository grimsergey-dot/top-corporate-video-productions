"""Single source for the site footer. Run: python3 scripts/footer.py
Replaces <footer class="ftr">…</footer> in every .html page and checks that every
sitemap URL is linked from the footer (or listed in NOT_IN_FOOTER)."""
import glob,re,os,sys,html
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E=html.escape
G=[
 ('Ranking',[('/','Top 20 studios of 2026'),('/#also','All qualified studios'),('/scores/','Full scores'),('/industries/','By industry'),('/industries/healthcare-pharma/','Healthcare & Medical'),('/industries/technology-saas/','B2B Tech & SaaS'),('/industries/manufacturing-industrial/','Manufacturing & Industrial'),('/government-video-production-companies/','Government video companies')]),
 ('Video types',[('/video-types/','All video types'),('/video-types/explainer-videos/','Explainer Videos'),('/video-types/brand-films-commercials/','Brand Films & Commercials'),('/video-types/animation-3d/','Animation & 3D'),('/video-types/ai-video/','AI Video Production')]),
 ('Prices & timing',[('/corporate-video-prices/','Corporate video prices'),('/corporate-video-prices/explainer-video-cost/','Explainer video cost'),('/corporate-video-prices/animated-video-production-cost/','Animated video cost'),('/corporate-video-prices/commercial-video-production-cost/','Commercial & brand film cost'),('/corporate-video-prices/government-video-contracts/','Government video contracts'),('/how-long-does-video-production-take/','How long video production takes')]),
 ('Plan your video',[('/video-script-timer/','Video script timer'),('/video-brief-template/','Video brief template'),('/animation-brief-template/','Animation brief template'),('/video-production-rfp-template/','Video production RFP template'),('/guides/healthcare-video-marketing/','Healthcare video marketing'),('/guides/saas-video-marketing/','SaaS video marketing'),('/guides/b2b-video-marketing/','B2B video marketing')]),
 ('About',[('/methodology/','Methodology'),('/methodology/#video-analysis','How we analyze videos'),('/feedback/','Suggest a correction'),('/feedback/','Nominate a studio'),('/feedback/','Contact'),('/privacy/','Privacy policy')]),
]
WIDE=[
 ('Video examples','/corporate-video-examples/','All corporate video examples',[
   ('By format',[('/corporate-video-examples/explainer-video-examples/','Explainer video examples'),('/corporate-video-examples/motion-graphics-3d-animation-examples/','Motion graphics & 3D animation'),('/corporate-video-examples/ai-video-examples/','AI video examples'),('/corporate-video-examples/testimonial-video-examples/','Testimonial video examples'),('/corporate-video-examples/about-us-video-examples/','About us video examples'),('/corporate-video-examples/company-culture-video-examples/','Company culture video examples'),('/corporate-video-examples/fundraising-video-examples/','Fundraising video examples')]),
   ('By technique',[('/corporate-video-examples/talking-head-video-examples/','Talking head video examples'),('/corporate-video-examples/b-roll-examples/','B-roll examples'),('/corporate-video-examples/color-grading-examples/','Color grading examples'),('/corporate-video-examples/practical-lighting-film/','Practical lighting examples'),('/corporate-video-examples/kinetic-typography-examples/','Kinetic typography examples'),('/corporate-video-examples/infographic-video-examples/','Infographic video examples')])]),
 ('Best videos of 2026','/best-videos/','All top-10 lists',[
   ('Top-10 lists',[('/best-videos/brand-videos-commercials/','Brand videos & commercials'),('/best-videos/explainer-videos/','Explainer videos'),('/best-videos/saas-explainer-videos/','SaaS explainer videos'),('/best-videos/b2b-videos/','B2B videos'),('/best-videos/healthcare-medical-videos/','Healthcare & medical videos'),('/best-videos/2d-animated-videos/','2D animated videos')])]),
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
