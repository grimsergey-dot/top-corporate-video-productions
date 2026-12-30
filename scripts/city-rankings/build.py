"""Build city ranking pages. Usage: python3 -I scripts/city-rankings/build.py
Inputs (outside the repo, in the research workspace):
  /home/claude/rating/v2/score_all.py   scoring + bands (imported)
  /home/claude/rating/v2/media.json     site, email, hood, tagline, reel, 5 best works
  /home/claude/rating/v2/top20_domains.json
Outputs: city-rankings/index.html, city-rankings/<slug>/index.html, city-rankings/methodology/index.html
"""
import json, html, os, re, sys, importlib.util, datetime
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RS='/home/claude/rating/v2'
spec=importlib.util.spec_from_file_location('score_all',RS+'/score_all.py'); SA=importlib.util.module_from_spec(spec); spec.loader.exec_module(SA)
E=lambda s: html.escape(str(s if s is not None else ''),quote=True)
MEDIA=json.load(open(RS+'/media_v2.json'))
TOP20=[dict(d=x['domain'],n=x['name'],r=x['rank']) for x in json.load(open(RS+'/top20_domains.json'))]
SITE='https://topcorporatevideoproduction.com'
SNAP='December 11, 2026'
CITIES=[
 dict(key='Washington DC',slug='washington-dc',name='Washington, DC',short='DC',area='inside the I-495 Beltway',
      h1='Best Corporate Video Production Companies in Washington, DC',
      title='Best Corporate Video Production Companies in Washington, DC (2026)',
      desc='Washington, DC corporate video production companies ranked on clients, local work, activity, reviews and team. Every studio verified: real office, 11+ client videos in 3 years.',
      screened='about 250 companies screened, plus 178 low-review suburb listings re-checked'),
 dict(key='Chicago',slug='chicago',name='Chicago',short='Chicago',area='within Chicago city limits',
      h1='Best Corporate Video Production Companies in Chicago',
      title='Best Corporate Video Production Companies in Chicago (2026)',
      desc='Chicago corporate video production companies ranked on clients, local work, activity, reviews and team. Every studio verified: real office, 11+ client videos in 3 years.',
      screened='116 Google Maps listings and 135 Clutch and DesignRush companies screened'),
 dict(key='New York',slug='new-york',name='New York City',short='NYC',area='in the five boroughs',
      h1='Best Corporate Video Production Companies in New York City',
      title='Best Corporate Video Production Companies in NYC (2026)',
      desc='New York City corporate video production companies ranked on clients, local work, activity, reviews and team. Every studio verified: real office, 11+ client videos in 3 years.',
      screened='223 Google Maps listings and 140 Clutch and DesignRush companies screened'),
 dict(key='San Francisco',slug='san-francisco',name='San Francisco',short='San Francisco',area='within San Francisco city limits',snap='December 16, 2026',
      h1='Best Corporate Video Production Companies in San Francisco',
      title='Best Corporate Video Production Companies in San Francisco (2026)',
      desc='San Francisco corporate video production companies ranked on clients, local work, activity, reviews and team. Every studio verified: real office, 11+ client videos in 3 years.',
      screened='311 companies screened, from 211 Google Maps listings plus Clutch, DesignRush and search results'),
 dict(key='Boston',slug='boston',name='Boston',short='Boston',area='inside the Route 128 (I-95) ring',snap='December 16, 2026',
      h1='Best Corporate Video Production Companies in Boston',
      title='Best Corporate Video Production Companies in Boston (2026)',
      desc='Boston corporate video production companies ranked on clients, local work, activity, reviews and team. Every studio verified: real office, 11+ client videos in 3 years.',
      screened='304 companies screened, from 240 Google Maps listings plus Clutch, DesignRush and search results'),
 dict(key='Atlanta',slug='atlanta',name='Atlanta',short='Atlanta',area='inside the I-285 Perimeter or the Atlanta city limits',snap='December 16, 2026',
      h1='Best Corporate Video Production Companies in Atlanta',
      title='Best Corporate Video Production Companies in Atlanta (2026)',
      desc='Atlanta corporate video production companies ranked on clients, local work, activity, reviews and team. Every studio verified: real office, 11+ client videos in 3 years.',
      screened='413 companies screened, from 369 Google Maps listings plus Clutch, DesignRush and search results'),
 dict(key='Dallas',slug='dallas',name='Dallas',short='Dallas',area='in Dallas or a city that borders it (Addison, Carrollton, Farmers Branch, Garland, Grand Prairie, Irving, Mesquite, Plano, Richardson and others)',snap='December 18, 2026',
      h1='Best Corporate Video Production Companies in Dallas',
      title='Best Corporate Video Production Companies in Dallas (2026)',
      desc='Dallas corporate video production companies ranked on clients, local work, activity, reviews and team. Every studio verified: real office, 11+ client videos in 3 years.',
      screened='about 380 companies screened, from more than 1,300 Google Maps listings in Dallas and the cities around it plus Clutch, DesignRush and search results'),
 dict(key='San Diego',slug='san-diego',name='San Diego',short='San Diego',area='in San Diego or a city that borders it (Chula Vista, Coronado, Del Mar, El Cajon, Escondido, Imperial Beach, La Mesa, Lemon Grove, National City, Poway, Santee, Solana Beach)',snap='December 18, 2026',
      h1='Best Corporate Video Production Companies in San Diego',
      title='Best Corporate Video Production Companies in San Diego (2026)',
      desc='San Diego corporate video production companies ranked on clients, local work, activity, reviews and team. Every studio verified: real office, 11+ client videos in 3 years.',
      screened='about 500 companies screened, from more than 740 Google Maps listings in San Diego and the cities that border it plus Clutch, DesignRush and search results'),
 dict(key='Las Vegas',slug='las-vegas',name='Las Vegas',short='Las Vegas',area='in Las Vegas, North Las Vegas or Henderson',snap='December 19, 2026',
      h1='Best Corporate Video Production Companies in Las Vegas',
      title='Best Corporate Video Production Companies in Las Vegas (2026)',
      desc='Las Vegas corporate video production companies ranked on clients, local work, activity, reviews and team. Every studio verified: real office, 11+ client videos in 3 years.',
      screened='about 400 companies screened, from more than 450 Google Maps listings in Las Vegas, North Las Vegas and Henderson plus Clutch, DesignRush and search results'),
 dict(key='Tampa',slug='tampa',name='Tampa',short='Tampa',area='in Hillsborough County (Tampa, Temple Terrace, Plant City and unincorporated areas such as Lutz)',snap='December 19, 2026',
      h1='Best Corporate Video Production Companies in Tampa',
      title='Best Corporate Video Production Companies in Tampa (2026)',
      desc='Tampa corporate video production companies ranked on clients, local work, activity, reviews and team. Every studio verified: real office, 11+ client videos in 3 years.',
      screened='about 390 companies screened, from more than 360 Google Maps listings in Hillsborough County plus Clutch, DesignRush and search results'),
 dict(key='Cincinnati',slug='cincinnati',name='Cincinnati',short='Cincinnati',area='in Hamilton County, Ohio, or in Kenton or Campbell County, Kentucky (Covington and Newport)',snap='December 20, 2026',
      h1='Best Corporate Video Production Companies in Cincinnati',
      title='Best Corporate Video Production Companies in Cincinnati (2026)',
      desc='Cincinnati corporate video production companies ranked on clients, local work, activity, reviews and team. Every studio verified: real office, 11+ client videos in 3 years.',
      screened='about 250 companies screened, from more than 460 Google Maps listings in Hamilton, Kenton and Campbell counties plus Clutch and search results'),
 dict(key='Houston',slug='houston',name='Houston',short='Houston',area='in Harris County (Houston, Tomball, Katy area and other unincorporated parts) or inside Houston city limits',snap='December 20, 2026',
      h1='Best Corporate Video Production Companies in Houston',
      title='Best Corporate Video Production Companies in Houston (2026)',
      desc='Houston corporate video production companies ranked on clients, local work, activity, reviews and team. Every studio verified: real office, 11+ client videos in 3 years.',
      screened='about 330 companies screened, from more than 720 Google Maps listings in Harris County plus Clutch and search results'),
 dict(key='Orlando',slug='orlando',name='Orlando',short='Orlando',area='in Orange County, Florida (Orlando, Winter Park, Maitland, Winter Garden and unincorporated areas such as Lake Nona and Dr. Phillips)',snap='December 29, 2026',
      h1='Best Corporate Video Production Companies in Orlando',
      title='Best Corporate Video Production Companies in Orlando (2026)',
      desc='Orlando corporate video production companies ranked on clients, local work, activity, reviews and team. Every studio verified: real office, 11+ client videos in 3 years.',
      screened='about 540 companies screened, from more than 800 Google Maps listings in and around Orange County plus Clutch and search results'),
 dict(key='Austin',slug='austin',name='Austin',short='Austin',area='in Travis County or inside Austin city limits',snap='December 29, 2026',
      h1='Best Corporate Video Production Companies in Austin',
      title='Best Corporate Video Production Companies in Austin (2026)',
      desc='Austin corporate video production companies ranked on clients, local work, activity, reviews and team. Every studio verified: real office, 11+ client videos in 3 years.',
      screened='about 590 companies screened, from more than 700 Google Maps listings in and around Travis County plus Clutch and search results'),
 dict(key='Kansas City',slug='kansas-city',name='Kansas City',short='Kansas City',area='in the five core counties of the Kansas City metro: Jackson, Clay and Platte in Missouri, Wyandotte and Johnson in Kansas',snap='December 30, 2026',
      h1='Best Corporate Video Production Companies in Kansas City',
      title='Best Corporate Video Production Companies in Kansas City (2026)',
      desc='Kansas City corporate video production companies ranked on clients, local work, activity, reviews and team. Every studio verified: real office, 11+ client videos in 3 years.',
      screened='about 385 companies screened, from about 675 Google Maps results across Jackson, Clay, Platte, Wyandotte and Johnson Counties'),
 dict(key='Jacksonville',slug='jacksonville',name='Jacksonville',short='Jacksonville',area='in Duval County, Florida (Jacksonville and the Beaches)',snap='December 30, 2026',
      h1='Best Corporate Video Production Companies in Jacksonville',
      title='Best Corporate Video Production Companies in Jacksonville (2026)',
      desc='Jacksonville corporate video production companies ranked on clients, local work, activity, reviews and team. Every studio verified: real office, 11+ client videos in 3 years.',
      screened='about 305 companies screened, from about 545 Google Maps results across Duval County'),
]
def shell():
    h=open(os.path.join(ROOT,'government-video-production-companies/index.html')).read()
    head=h[:h.find('<title>')]; tail_head=h[h.find('</head>'):h.find('<nav class="crumbs"')]
    m=re.search(r'<footer class="ftr">.*?</footer>',h,re.S); foot=m.group(0)
    after=h[h.find('</footer>')+len('</footer>'):]
    return head,tail_head,foot,after
HEAD,HDR,FOOT,AFTER=shell()
CSS='''<style>
.crh{position:relative;padding:24px 0 calc(max(25vw,170px) + 24px);margin-bottom:56px;border-bottom:1.5px solid #1C0A45}
.crh .bg{position:absolute;left:50%;bottom:0;width:100vw;max-width:none;height:max(25vw,170px);transform:translateX(-50%);z-index:0;pointer-events:none}
.crh .bg svg,.crh .bg img{width:100%;height:100%;display:block;object-fit:cover;object-position:bottom}
.crh>*:not(.bg){position:relative;z-index:1}
.crh h1{margin:14px 0 0;font-size:60px;line-height:1.05;font-weight:600;max-width:980px}
.crh .intro{margin:22px 0 0;font-size:19px;line-height:1.6;color:#3D2C6B;max-width:760px}
.crh .facts{display:flex;flex-wrap:wrap;gap:36px;margin-top:30px}
.crh .facts b{display:block;font:600 34px/1 "Unbounded",Inter,sans-serif;color:#5B3BEB}
.crh .facts span{font-size:14px;color:#4A3B78}
.crh .ctas{display:flex;flex-wrap:wrap;gap:12px;margin-top:30px}
.crband{margin:64px 0 8px}
.crband h2{margin:0;font-size:44px;line-height:1.1;font-weight:600}
.crband p{margin:10px 0 0;color:#4A3B78;max-width:720px;font-size:16px;line-height:1.6}
.feat .crbtns{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}
.dpanel-in.crwg{grid-template-columns:repeat(5,minmax(0,1fr))}
@media (max-width:1100px){.dpanel-in.crwg{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:620px){.dpanel-in.crwg{grid-template-columns:1fr}}
.crw{padding:0!important;overflow:hidden;cursor:pointer;display:flex;flex-direction:column;text-decoration:none;color:#F5F2FF}
.crw .th{position:relative;aspect-ratio:16/9;background:#2B1478}
.crw .th img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.crw .th i{position:absolute;left:50%;top:50%;width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;background:rgba(245,242,255,.92);display:flex;align-items:center;justify-content:center}
.crw .tx{padding:16px 18px 20px}
.crw .tt{font-weight:600;font-size:15px;line-height:1.35}
.crw .tc{font-size:13px;color:#CFC4FF;margin-top:6px}
.crw:hover .th img{transform:scale(1.03);transition:transform .5s}
.crtable{width:100%;border-collapse:collapse;font-size:15px;margin-top:20px}
.crtable th,.crtable td{text-align:left;padding:12px 10px;border-bottom:1px solid #D9D0FF}
.crtable th{font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:#4A3B78}
.crtable td.n{text-align:right;font-variant-numeric:tabular-nums}
.crtw{overflow-x:auto}
.crcities{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:20px}
.crcities a{display:block;background:#fff;border-radius:20px;padding:24px;text-decoration:none;color:#1C0A45;border:1.5px solid #1C0A45}
.crcities a b{display:block;font:600 22px/1.2 "Unbounded",Inter,sans-serif}
.crcities a span{display:block;margin-top:8px;color:#4A3B78;font-size:14px}
.crnote{background:#fff;border-radius:20px;padding:28px;margin-top:20px;font-size:16px;line-height:1.65}
.crsec{margin-top:72px}
.crsec h2{font-size:40px;line-height:1.1;margin:0;font-weight:600}
@media (max-width:1100px){.crh h1{font-size:46px}.crcities{grid-template-columns:1fr}}
@media (max-width:760px){.crh h1{font-size:34px}.crh .intro{font-size:17px}.crband h2,.crsec h2{font-size:30px}.crh .facts{gap:22px}.crh .facts b{font-size:26px}
 .crtable{font-size:13px}.crtable th,.crtable td{padding:9px 6px}}
</style>'''
def head(title,desc,url,img=SITE+'/assets/og/prices.png',jsonld=''):
    return (HEAD+'<title>'+E(title)+'</title>\n<meta name="description" content="'+E(desc)+'">\n<link rel="canonical" href="'+url+'">\n'
      '<meta property="og:type" content="website"><meta property="og:url" content="'+url+'"><meta property="og:title" content="'+E(title)+'"><meta property="og:description" content="'+E(desc)+'"><meta property="og:site_name" content="Top Corporate Video Productions">'
      '<meta property="og:image" content="'+img+'"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">\n'
      '<link rel="stylesheet" href="/assets/site.css?v=1796180000">\n'+CSS+jsonld+'\n'+HDR)
def page(title,desc,url,crumbs,body,scripts='',jsonld=''):
    h=head(title,desc,url,jsonld=jsonld)
    h=h.replace('<link rel="stylesheet" href="/assets/site.css?v=1796180000">\n','') if 'site.css' in HEAD else h
    return h+'<nav class="crumbs" aria-label="Breadcrumb">'+crumbs+'</nav>\n'+body+'\n</div>\n'+FOOT+AFTER.replace('</body>',scripts+'</body>')
def clean_title(t):
    t=str(t or '')
    if '_' in t or re.search(r'(?i)\b(final|master|v\d+|vt|clean)\b',t):
        t=t.replace('_',' ')
        t=re.sub(r'(?i)\b(final(cut)?|master|clean|v\d+[a-z0-9]*|vt|\d{3,4}p|16x9|9x16|1x1|4x5)\b',' ',t)
        t=re.sub(r'\s*[-–|]+\s*$','',re.sub(r'\s{2,}',' ',t)).strip(' -_|')
    return t
def slug(s): return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
def dom(u):
    m=re.match(r'https?://(?:www\.)?([^/]+)',u or ''); return m.group(1).lower() if m else ''
def top_clients(d,k=6):
    T={'A':10,'B':6,'C':3,'D':1}
    cl=sorted(d['clients'],key=lambda c:-T[c[1]])
    out=[]
    for c in cl:
        n=re.sub(r'\s*\(.*?\)','',c[0]).strip()
        if n and n not in out: out.append(n)
    return out[:k]
BANDTXT={'Leaders':'Top of the city on our criteria, and stable there: they stay in the top quarter in at least 80% of 2,000 simulated variations of the scoring.',
 'Strong group':'Close to each other; small changes in judgment reorder them. Each stays in the top half in at least half of the variations.',
 'Also qualified':'Passed every gate — real office, the right kind of company, a team, 11+ client videos in three years — and scored below the groups above.'}
PLAY='<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="#1C0A45"><path d="M7 4 L20 12 L7 20 Z"></path></svg>'
def build_city(c,allc):
    S=SA.apply_overrides(dict(SA.load(SA.CITIES[c['key']]))); S={k:v for k,v in S.items() if k not in SA.EXCLUDE and v['works3y']>=11 and not v.get('gate')}
    P={k:SA.parts(d) for k,d in S.items()}; R=SA.mc(S); B=SA.bands(S,R)
    rows=sorted(S,key=lambda k:(-round(SA.total(P[k]),1),sum(R[k])/len(R[k])))  # tie-break as score_all.py
    stage=0; band={}
    for k in rows:
        b=B[k]
        if stage==0 and b[1]<0.8: stage=1
        if stage==1 and b[2]<0.5: stage=2
        band[k]=['Leaders','Strong group','Also qualified'][stage]
    data=[]; cards=[]; cur=None
    for i,k in enumerate(rows):
        d=S[k]; M=MEDIA.get(k,{}); p=P[k]; tot=SA.total(p); u=M.get('site') or d.get('url') or ''
        dm=dom(u); cls=top_clients(d)
        reel=M.get('reel') or None; best=[w for w in (M.get('best') or []) if w.get('em')][:5]
        fx=lambda x: dict(x,th=str(x.get('th','')).replace('maxresdefault','hqdefault'))
        reel=fx(reel) if reel else None; best=[fx(w) for w in best]
        fx=lambda x: dict(x,th=str(x.get('th','')).replace('maxresdefault','hqdefault'))
        if reel: reel=fx(dict(reel,t=clean_title(reel.get('t',''))))
        best=[fx(dict(w,t=clean_title(w.get('t','')))) for w in best]
        data.append(dict(n=k,d=dm,u=u,r=i+1,s=f'{tot:.1f}',e=1 if M.get('email') else 0,reel=reel,best=best))
        if band[k]!=cur:
            cur=band[k]; cards.append(f'<div class="crband" id="{slug(cur)}"><div class="chip eyebrow">{E(c["name"])}</div><h2 class="disp">{E(cur)}</h2><p>{E(BANDTXT[cur])}</p></div>')
        chips=''.join(f'<span class="chip">{E(x)}</span>' for x in [M.get('hood') or c['short'],M.get('type') or ''] if x)
        pid='d-'+slug(c['slug']+'-'+k)
        reelhtml=''
        if reel:
            reelhtml=(f'<a class="reel" href="{E(reel.get("u") or reel["em"])}" target="_blank" rel="noopener nofollow" data-cursor="play" data-studio="{E(k)}" data-cr="{i}:r" aria-label="Play {E(k)} {"showreel" if reel.get("isreel",True) else "featured work"}">'
              f'<img src="{E(reel.get("th",""))}" alt="" loading="lazy" decoding="async"><span class="reel-t">{"Showreel" if reel.get("isreel",True) else "Featured work"} · {E(k)}</span><span class="reel-b">{E(clean_title(reel.get("t","")))}</span><span class="playstatic">{PLAY.replace("18","20")}</span></a>')
        else:
            reelhtml=(f'<a class="reel" href="{E(u)}" target="_blank" rel="noopener" data-studio="{E(k)}" data-place="card-reel"><span class="reel-t">Work · {E(k)}</span><span class="reel-b">This studio keeps its videos on its own site. Watch them there ↗</span></a>')
        works=''.join(f'<a class="pcard crw" href="{E(w.get("u") or w["em"])}" target="_blank" rel="noopener nofollow" data-cr="{i}:{j}" data-studio="{E(k)}"><div class="th"><img src="{E(w.get("th",""))}" alt="" loading="lazy" decoding="async"><i>{PLAY}</i></div><div class="tx"><div class="tt">{E(clean_title(w.get("t","")))}</div><div class="tc">{E(" · ".join(x for x in [w.get("c",""),str(w.get("y","") or "")] if x))}</div></div></a>' for j,w in enumerate(best))
        cards.append(f'''<article class="feat-wrap rv" id="{slug(k)}"><div class="feat"><div>
<div style="display:flex;align-items:baseline;gap:22px"><span class="feat-n disp">{i+1}</span><div><h3 class="disp"><a class="namelink" href="{E(u)}" target="_blank" rel="noopener" data-studio="{E(k)}" data-place="name">{E(k)}</a></h3><div class="chips" style="margin-top:10px">{chips}</div></div></div>
<p class="tag">{E(M.get("tagline",""))}</p><p class="cl">{E(" · ".join(cls))}</p>
<div class="scoreline"><div><div class="score-n disp">{tot:.1f}</div><div class="score-l">score / 100</div></div><div class="bar"><i style="width:{tot:.1f}%"></i></div><a class="visit" href="{E(u)}" target="_blank" rel="noopener" data-studio="{E(k)}" data-place="card">Visit site ↗</a></div>
<div class="crbtns"><button type="button" class="btn btn-dark btn-sm" data-cr="{i}:b">Send a brief</button>{'<button type="button" class="btn btn-ghost btn-sm" data-details data-studio="'+E(k)+'" aria-expanded="false" aria-controls="'+pid+'" data-lbl="'+(str(len(best))+' best works' if len(best)>1 else 'Best work')+'"><span class="lbl">'+(str(len(best))+' best works' if len(best)>1 else 'Best work')+'</span><svg class="chev" aria-hidden="true" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M6 9l6 6 6-6"/></svg></button>' if best else ''}</div>
</div>{reelhtml}</div>{'<div class="dpanel" id="'+pid+'"><div class="dpanel-in crwg">'+works+'</div></div>' if best else ''}</article>''')
    # score table
    trs=''.join(f'<tr><td>{i+1}</td><td><a href="#{slug(k)}">{E(k)}</a></td><td>{E(band[k])}</td><td class="n"><b>{SA.total(P[k]):.1f}</b></td><td class="n">{P[k]["c"]*1.25:.1f}</td><td class="n">{P[k]["l"]*1.25:.1f}</td><td class="n">{P[k]["a"]*1.25:.1f}</td><td class="n">{P[k]["r"]*1.25:.1f}</td><td class="n">{P[k]["t"]*1.25:.1f}</td><td class="n">{S[k]["works3y"]}</td></tr>' for i,k in enumerate(rows))
    table=('<section class="crsec" id="scores"><div class="chip eyebrow">Full scores</div><h2 class="disp">How the scores break down</h2>'
      '<div class="crtw"><table class="crtable"><thead><tr><th>#</th><th>Studio</th><th>Group</th><th>Total /100</th><th>Clients /37.5</th><th>Local /18.75</th><th>Activity /18.75</th><th>Reviews /18.75</th><th>Team /6.25</th><th>Client videos, 3 yrs</th></tr></thead><tbody>'+trs+'</tbody></table></div></section>')
    others=''.join(f'<a href="/city-rankings/{o["slug"]}/"><b>{E(o["name"])}</b><span>Best corporate video production companies in {E(o["name"])}</span></a>' for o in allc if o['slug']!=c['slug'])
    leaders=[k for k in rows if band[k]=='Leaders']
    intro=(f'We checked every corporate video production company with an office {c["area"]} against the same rules: a real office, commissioned work for organizations, a team, and at least 11 finished client videos in the last three years. '
           f'{len(rows)} companies qualified. They are ranked on their clients, local clients, activity, Google reviews and team — no studio paid to be listed.')
    hero=(f'<section class="crh"><div class="bg"><img src="/assets/city/{c["slug"]}.svg" alt="" width="1440" height="360"></div>'
      f'<div class="chip eyebrow">City ranking · 2026</div><h1 class="disp">{E(c["h1"])}</h1><p class="intro">{E(intro)}</p>'
      f'<div class="facts"><div><b>{len(rows)}</b><span>companies qualified</span></div><div><b>{len(leaders)}</b><span>leaders</span></div><div><b>0</b><span>paid placements</span></div></div>'
      f'<div class="ctas"><button type="button" class="btn btn-dark" id="cr-top-brief">Send your brief to top {E(c["short"])} studios</button><a class="btn btn-ghost" href="#scores">Full scores</a><a class="btn btn-ghost" href="/city-rankings/methodology/">How we rank</a></div></section>')
    how=(f'<section class="crsec" id="how"><div class="chip eyebrow">Method</div><h2 class="disp">How this ranking was made</h2>'
      f'<div class="crnote"><p style="margin-top:0">Data snapshot: {c.get("snap",SNAP)}. Candidates: {E(c["screened"])}. Each qualifying studio passed four gates — a real office {c["area"]} (no virtual offices, home addresses or satellite listings of national companies), commissioned video for organizations as the main business, a team rather than one person, and at least 11 distinct finished client videos published in the last three years. '
      f'Scores combine the five strongest clients with a visible finished video in those three years, the share of local clients, activity, Google reviews and the named team. Groups show how stable a position is when the scoring is varied.</p>'
      f'<p>Top Corporate Video Production is published by Lava Media, itself a video production company. Lava Media has no office in this city and is not eligible here. The research was carried out with Claude, an AI model, under written rules, and re-checked by separate AI reviewers; the site’s editor approves each ranking.</p>'
      f'<p style="margin-bottom:0"><a href="/city-rankings/methodology/">Full methodology and limitations →</a> · <a href="/feedback/">Send a correction with a public source →</a></p></div></section>')
    oth=f'<section class="crsec"><div class="chip eyebrow">More cities</div><h2 class="disp">Other city rankings</h2><div class="crcities">{others}</div></section>'
    body=hero+''.join(cards)+table+how+oth
    lava=next((t for t in TOP20 if t['d']=='lavamedia.us'),{'r':3})
    crdata=dict(city=c['name'],slug=c['slug'],st=data,top20=TOP20,lavaRank=lava['r'])
    scripts=('<script>window.TCVP_BRIEF_LIVE=true;window.CR_DATA='+json.dumps(crdata,ensure_ascii=False).replace('</','<\\/')+';</script>\n'
             '<script src="/assets/cityrank.js?v='+VER+'" defer></script>\n')
    url=f'{SITE}/city-rankings/{c["slug"]}/'
    ld={'@context':'https://schema.org','@type':'ItemList','name':c['h1'],'itemListOrder':'https://schema.org/ItemListOrderDescending','numberOfItems':len(rows),
        'itemListElement':[{'@type':'ListItem','position':i+1,'item':{'@type':'Organization','name':k,'url':MEDIA.get(k,{}).get('site') or S[k].get('url','')}} for i,k in enumerate(rows)]}
    jsonld='<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>'
    crumbs='<a href="/">Ranking</a> / <a href="/city-rankings/">City rankings</a> / '+E(c['name'])
    return page(c['title'],c['desc'],url,crumbs,body,scripts,jsonld),rows,band
VER=str(int(datetime.datetime.now().timestamp()))
def md2html(md):
    out=[];inlist=False;intable=False
    for line in md.split('\n'):
        if line.startswith('|'):
            cells=[x.strip() for x in line.strip('|').split('|')]
            if set(''.join(cells))<=set('-: '): continue
            if not intable: out.append('<div class="crtw"><table class="crtable"><thead><tr>'+''.join('<th>'+inl(x)+'</th>' for x in cells)+'</tr></thead><tbody>'); intable=True; continue
            out.append('<tr>'+''.join('<td>'+inl(x)+'</td>' for x in cells)+'</tr>'); continue
        if intable: out.append('</tbody></table></div>'); intable=False
        if line.startswith('- '):
            if not inlist: out.append('<ul>'); inlist=True
            out.append('<li>'+inl(line[2:])+'</li>'); continue
        if inlist: out.append('</ul>'); inlist=False
        m=re.match(r'^(\d+)\. (.*)',line)
        if line.startswith('## '): out.append('<h2 class="disp" style="font-size:30px;margin:44px 0 12px">'+inl(line[3:])+'</h2>')
        elif line.startswith('# '): continue
        elif m: out.append('<p>'+m.group(1)+'. '+inl(m.group(2))+'</p>')
        elif line.strip(): out.append('<p>'+inl(line)+'</p>')
    if inlist: out.append('</ul>')
    if intable: out.append('</tbody></table></div>')
    return '\n'.join(out)
def inl(s):
    s=E(s); s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s); return s
def patch_others(new):
    # add a link to the new city on the hub and on already-published city pages, without rebuilding them
    import glob
    link=f'<a href="/city-rankings/{new["slug"]}/"><b>{E(new["name"])}</b><span>Best corporate video production companies in {E(new["name"])}</span></a>'
    for f in glob.glob(os.path.join(ROOT,'city-rankings','*','index.html')):
        if f'/city-rankings/{new["slug"]}/index.html' in f or '/methodology/' in f: continue
        h=open(f).read()
        if f'href="/city-rankings/{new["slug"]}/"' in h or '<div class="crcities">' not in h: continue
        h=h.replace('<div class="crcities">','<div class="crcities">'+link,1); open(f,'w').write(h); print('patched',f)
def main():
    allc=CITIES; summary={}
    only=[a.split('=',1)[1] for a in sys.argv if a.startswith('--only=')]
    if only:
        for c in allc:
            if c['slug'] not in only: continue
            h,rows,band=build_city(c,allc)
            os.makedirs(os.path.join(ROOT,'city-rankings',c['slug']),exist_ok=True)
            open(os.path.join(ROOT,'city-rankings',c['slug'],'index.html'),'w').write(h)
            patch_others(c)
            hub=os.path.join(ROOT,'city-rankings','index.html'); hh=open(hub).read()
            if f'href="/city-rankings/{c["slug"]}/"' not in hh:
                tile=f'<a href="/city-rankings/{c["slug"]}/"><b>{E(c["name"])}</b><span>{len(rows)} qualified · leaders: {E(", ".join(k for k in rows if band[k]=="Leaders"))}</span></a>'
                i=hh.index('<div class="crcities">')+len('<div class="crcities">'); j=hh.index('</div>',i)
                hh=hh[:j]+tile+hh[j:]; open(hub,'w').write(hh); print('hub tile added')
            print(c['slug'],len(rows),[k for k in rows if band[k]=='Leaders'])
        return
    for c in allc:
        h,rows,band=build_city(c,allc)
        os.makedirs(os.path.join(ROOT,'city-rankings',c['slug']),exist_ok=True)
        open(os.path.join(ROOT,'city-rankings',c['slug'],'index.html'),'w').write(h)
        summary[c['slug']]=(rows,band)
    # hub
    tiles=''.join(f'<a href="/city-rankings/{c["slug"]}/"><b>{E(c["name"])}</b><span>{len(summary[c["slug"]][0])} qualified · leaders: {E(", ".join(k for k in summary[c["slug"]][0] if summary[c["slug"]][1][k]=="Leaders"))}</span></a>' for c in allc)
    hub=(f'<section class="crh" style="padding-bottom:40px"><div class="chip eyebrow">City rankings · 2026</div><h1 class="disp">Best Corporate Video Production Companies by City</h1>'
         f'<p class="intro">Local rankings of corporate video production companies, built on the same rules in every city: a verified office, commissioned work for organizations, a team, and 11+ finished client videos in the last three years.</p></section>'
         f'<div class="crcities">{tiles}</div><section class="crsec"><div class="crnote"><a href="/city-rankings/methodology/">How we rank cities →</a></div></section>')
    open(os.path.join(ROOT,'city-rankings','index.html'),'w').write(page('Best Corporate Video Production Companies by City (2026)','Local rankings of corporate video production companies in 16 US cities, from New York and Chicago to Kansas City and Jacksonville, built on the same verified rules.',SITE+'/city-rankings/','<a href="/">Ranking</a> / City rankings',hub))
    md=open(RS+'/methodology_en.md').read()
    body='<section class="crh" style="padding-bottom:40px"><div class="chip eyebrow">City rankings</div><h1 class="disp">How We Rank Corporate Video Production Companies by City</h1></section><div class="prose" style="max-width:860px;font-size:17px;line-height:1.7">'+md2html(md)+'</div>'
    os.makedirs(os.path.join(ROOT,'city-rankings','methodology'),exist_ok=True)
    open(os.path.join(ROOT,'city-rankings','methodology','index.html'),'w').write(page('City Rankings Methodology: How We Rank Video Production Companies','How the city rankings of corporate video production companies are built: gates, scoring, groups, checks, limitations and disclosures.',SITE+'/city-rankings/methodology/','<a href="/">Ranking</a> / <a href="/city-rankings/">City rankings</a> / Methodology',body))
    for s,(rows,band) in summary.items(): print(s,len(rows),[k for k in rows if band[k]=='Leaders'])
if __name__=='__main__': main()
