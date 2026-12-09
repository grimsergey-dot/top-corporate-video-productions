"""Brand commercials gallery page: /commercials/<slug>/.
  python3 -I scripts/research-report/gallery.py scripts/research-report/brands/<brand>
Needs in the brand folder: commercials.py (texts), ads_lib.json (Google ad library export:
[vid, first_seen, last_seen, creatives, dur]), ads_extra.json (YouTube page data and oEmbed
titles for ads not in the analysis), videos.json and <brand>_videos.json (from prep.py)."""
import re,html,json,os,runpy,sys,datetime,time
sys.dont_write_bytecode=True
HERE=os.path.dirname(os.path.abspath(__file__))
SITE=os.path.abspath(os.path.join(HERE,'..','..'))
BR=os.path.abspath(sys.argv[1])
os.chdir(BR)
C=runpy.run_path('commercials.py'); D=runpy.run_path('data.py')
E_=html.escape
ref=open(SITE+'/video-production-rfp-template/index.html').read()
HEADER=ref[ref.index('<div class="page">'):ref.index('<nav class="crumbs"')]
FOOTER=ref[ref.index('<footer'):]
IMG=f"/research/{C['REPORT']}/img/"
META=json.load(open('imgmeta.json'))

# ---------- data ----------
VV=json.load(open('videos.json'))['v']
RAW={r['vid'][3:]:r for r in json.load(open(f"{os.path.basename(BR)}_videos.json"))}
LIB=json.load(open('ads_lib.json')); X=json.load(open('ads_extra.json'))
src=open('prep.py').read(); DROP=set(re.findall(r"'([\w-]{11})'",src[src.index('DROP='):src.index('\n',src.index('DROP='))]))|set(X.get('dropped_401',[]))
def mmss(s): s=int(s or 0); return f'{s//60}:{s%60:02d}'
def num(n):
    if n is None: return ''
    return f'{n/1e6:.2f}'.rstrip('0').rstrip('.')+'M' if n>=1e6 else (f'{n/1e3:.0f}K' if n>=10000 else f'{n:,}')
MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
def day(s): y,m,d=map(int,s.split('-')); return f'{MON[m-1]} {d}'
LAST=max(a[2] for a in LIB)
_LAST1=(datetime.date.fromisoformat(LAST[:10])-datetime.timedelta(days=1)).isoformat()
def air(fs,ls): return f'{day(fs)} – '+('still running' if ls>=_LAST1 else f'{day(ls)}, {ls[:4]}')
def beats_desc(r):
    s=[m.group(1).strip() for m in re.finditer(r'"summary":"((?:[^"\\]|\\.)*)"',(r or {}).get('beats') or '')]
    out=''
    for x in s:
        x=x.replace('\\"','"')
        if len(out)+len(x)>260: break
        out+=(' ' if out else '')+(x if x.endswith('.') else x+'.')
    return out
AU_LABEL={'ad upload channel':'Ad upload channel'}
items={}
for vid,fs,ls,n,dur in LIB:
    if vid in DROP: continue
    o=VV.get(vid); w=X['watch'].get(vid); oe=X['oe'].get(vid)
    t=(o['t'] if o else re.sub(r'\s*\|\s*'+re.escape(C['BRAND'])+r'\s*$','',oe[0]))
    ch=(o['ch'].split('·',1)[1].strip() if o else oe[1])
    au=AU_LABEL.get(ch,ch)
    cat='deere' if au==C['BRAND'] else ('upload' if au=='Ad upload channel' else 'dealer')
    v=w[0] if w else (o['v'] if o else None); d=(w[1] if w else 0) or (o['dur'] if o else 0) or round(dur or 0)
    items[vid]=dict(id=vid,t=t,au=au,cat=cat,dur=d,d=mmss(d),v=v,vs=num(v),pub=(w[2] if w else None),unl=bool(w[3]) if w else None,fs=fs,ls=ls,
                    desc=C['DESC_OVR'].get(vid) or beats_desc(RAW.get(vid)),hq=(o or {}).get('hq',''),an=vid in RAW and bool(RAW[vid].get('model')))
# one version per spot: same title -> keep the most watched
DUPS=[]
g={}
for k,o in items.items(): g.setdefault(o['t'].lower(),[]).append(k)
for ks in g.values():
    for k in sorted(ks,key=lambda k:-(items[k]['v'] or 0))[1:]: items.pop(k); DROP.add(k); DUPS.append(k)
# channel videos (brand spots and creator collaborations)
CH={}
for k in C['CHANNEL_IDS']:
    o=VV[k]; r=RAW[k]
    CH[k]=dict(id=k,t=o['t'],au='@'+o['acc'].split(':')[1],cat='channel',dur=o['dur'],d=o['d'],v=o['v'],vs=o['vs'],pub=(r.get('pub') or '')[:10],unl=False,fs=None,ls=None,desc=beats_desc(r),hq=o['hq'],an=True)
ALL={**items,**CH}
N=dict(n=len(items),unl=sum(1 for o in items.values() if o['unl']),deere=sum(o['cat']=='deere' for o in items.values()),
       dealer=sum(o['cat']=='dealer' for o in items.values()),upload=sum(o['cat']=='upload' for o in items.values()),skipped=len([v for v in DROP if v not in items and any(v==a[0] for a in LIB)]))
N['dups']=len(DUPS); N['noemb']=N['skipped']-N['dups']
from collections import Counter
top=[a for a,_ in Counter(o['au'] for o in items.values() if o['cat']=='dealer').most_common(4)]
N['dealers_named']=', '.join(top[:-1])+' and '+top[-1]
new=sorted([o for o in items.values() if o['fs']>='2026-11-01' and o['cat']!='upload'],key=lambda o:o['fs'],reverse=True)
still=[o for o in items.values() if o['cat']=='deere' and air(o['fs'],o['ls']).endswith('still running')]
N['newest']=('The newest ads in Google’s library at our last check (December 3, 2026) are '+'; '.join(f'“{o["t"]}” by {o["au"]} (from {day(o["fs"])})' for o in new)+'. '
             +'Deere’s own spots still on air in December: '+', '.join(f'“{o["t"]}”' for o in sorted(still,key=lambda o:-(o['v'] or 0)))+'. The biggest spot of the year, the MLB commercial “Take Me Out to the Ball Game”, ran from May 4 to June 1.')
_nm=Counter(o['fs'][:7] for o in items.values()).most_common(1)[0][0]
N['newmon']=['January','February','March','April','May','June','July','August','September','October','November','December'][int(_nm[5:])-1]
N['newcnt']=sum(o['fs'][:7]==_nm for o in items.values()); N['newdeal']=sum(o['fs'][:7]==_nm and o['cat']=='dealer' for o in items.values())
F=lambda s:s.format(**N)
print(N)

# ---------- markup ----------
def inline(t):
    t=E_(t,quote=False)
    t=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t)
    return t
def yt(o,cls='vr-yt'):
    badge='<span class="cg-unl">Unlisted</span>' if o['unl'] else ''
    return f'<a class="{cls}" href="https://www.youtube.com/watch?v={o["id"]}" target="_blank" rel="noopener nofollow" data-k="{o["id"]}" aria-label="Play video: {E_(o["t"])}"><img src="https://i.ytimg.com/vi/{o["id"]}/hqdefault.jpg" alt="{E_(o["t"])}" loading="lazy" width="480" height="360" referrerpolicy="no-referrer"><span class="vr-play" aria-hidden="true"></span><span class="vr-dur">{o["d"]}</span>{badge}</a>'
def meta(o): return ' · '.join(x for x in [o['au'],o['d'],(o['vs']+' views' if o['vs'] else '')] if x)
def when(o): return (f'<span class="cg-air">On air: {air(o["fs"],o["ls"])}</span>' if o['fs'] else (f'<span class="cg-air">Published {day(o["pub"])}, {o["pub"][:4]}</span>' if o['pub'] else ''))
def card(o,desc=True):
    return f'<article class="vr-wc cg-c" data-cat="{o["cat"]}">{yt(o)}<h3>{E_(o["t"],quote=False)}</h3><p>{E_(meta(o))}</p>{when(o)}'+(f'<p class="cg-d">{E_(o["desc"],quote=False)}</p>' if desc and o['desc'] else '')+'</article>'
def sec(sid,chip,h2,body): return f'<section class="vr-sec" id="{sid}"><header class="vr-sh"><span class="chip">{E_(chip)}</span><h2 class="disp">{E_(h2,quote=False)}</h2></header>{body}</section>'
def key(t,lab='Key takeaway'): return f'<div class="vr-key"><div class="vr-key-l">{lab}</div><p>{inline(t)}</p></div>'
def scard(c,extra=''):
    m=META[c['img']]
    st=''.join(f'<div><b class="disp">{E_(n)}</b><span>{E_(l,quote=False)}</span></div>' for n,l in c['stats'])
    return f'<figure class="vr-sc"><div class="vr-sc-t"><span class="chip">{E_(c["kicker"])}</span><p class="vr-sc-h disp">{E_(c["title"],quote=False)}</p><div class="vr-sc-n">{st}</div>{extra}</div><div class="vr-sc-pic"><img src="{IMG}{c["img"]}.webp" alt="" loading="lazy" width="{m["w"]}" height="{m["h"]}"></div></figure>'
def ul(pts): return '<ul class="vr-ul">'+''.join(f'<li>{inline(F(x))}</li>' for x in pts)+'</ul>'

# hero
H=items[C['HERO_ID']]
hero=f'''<section class="vr-hero cg-hero">
<div class="vr-hero-l">
<div class="chips"><a class="chip" href="/research/{C['REPORT']}/">{E_(C['BRAND'])} video research</a><span class="chip">Updated Dec 9, 2026</span></div>
<h1 class="disp">{E_(C['H1'])}</h1>
<p class="vr-lede">{E_(F(C['LEDE']))}</p>
<div class="vr-cta"><a class="btn btn-dark" href="#all">Watch all {N['n']} commercials</a><a class="btn btn-ghost" href="/research/{C['REPORT']}/">Read the full report</a></div>
<p class="vr-by">{E_(C['BYLINE'])}</p>
</div>
<figure class="vr-hero-r cg-feat">{yt(H,'vr-yt cg-feat-v')}<figcaption>{C['HERO_CAP']}</figcaption></figure>
</section>
<section class="vr-facts" aria-label="Three facts">{''.join(f'<div class="disp">{E_(F(x))}</div>' for x in C['FACTS'])}</section>'''

# all commercials
order={c:i for i,(c,_) in enumerate(C['CATS'])}
ids=sorted(items,key=lambda k:(order[items[k]['cat']],-(items[k]['v'] or 0)))
cnt=Counter(o['cat'] for o in items.values())
chips=f'<button type="button" class="chip on" data-f="">All commercials <span class="muted">{N["n"]}</span></button>'+''.join(f'<button type="button" class="chip" data-f="{c}">{E_(n)} <span class="muted">{cnt[c]}</span></button>' for c,n in C['CATS'] if cnt.get(c))
s_all=sec('all','All commercials',f'All {N["n"]} {C["BRAND"]} commercials of 2026',f'<p class="vr-gal-i">{E_(F(C["ALL_INTRO"]))}</p><div class="chips vr-filter" role="group" aria-label="Filter by type">{chips}</div><div class="vr-gal cg-gal" data-step="12">{"".join(card(items[k]) for k in ids)}</div><div class="vr-more"><button type="button" class="btn btn-ghost">Load more commercials</button></div>')

# air dates: Deere spots (Gantt) + all ads on air per month
M0,M1=3,12
def xpos(s): y,m,d=map(int,s.split('-')); return ((m-M0)+(d-1)/31)/(M1-M0+1)*100
deere=sorted([o for o in items.values() if o['cat']=='deere'],key=lambda o:o['fs'])
rows=''.join(f'<a class="cg-gr" href="https://www.youtube.com/watch?v={o["id"]}" data-k="{o["id"]}"><span class="cg-gl"><b>{E_(o["t"])}</b><i>{E_(air(o["fs"],o["ls"]))}{" · "+o["vs"]+" views" if o["vs"] else ""}</i></span><span class="cg-gt"><i style="left:{xpos(o["fs"]):.2f}%;width:{max(xpos(o["ls"])-xpos(o["fs"]),1.2):.2f}%"></i></span></a>' for o in deere)
months=[]
for m in range(M0,M1+1):
    a=f'2026-{m:02d}-01'; b=f'2026-{m:02d}-31'
    on=[o for o in items.values() if o['fs']<=b and o['ls']>=a]
    months.append((MON[m-1],sum(o['cat']=='deere' for o in on),sum(o['cat']!='deere' for o in on)))
mx=max(d+x for _,d,x in months)
axis=''.join(f'<span>{m}</span>' for m,_,_ in months)
bars=''.join(f'<div class="cg-mb"><div class="cg-mb-s" style="height:{(d+x)/mx*100:.1f}%"><i style="flex:{x}"></i><u style="flex:{d}"></u></div><b>{d+x}</b><span>{m}</span></div>' for m,d,x in months)
peak=max(months,key=lambda t:t[2])
s_air=sec('air-dates','Air dates',f'When each {C["BRAND"]} commercial ran in 2026',key(F(C['AIR_KEY']))+
 f'<figure class="cg-air-f"><div class="cg-gh"><h3 class="disp">{E_(C["BRAND"])}’s own spots</h3><div class="cg-ax">{axis}</div></div><div class="cg-g">{rows}</div>'
 f'<div class="cg-mh"><h3 class="disp">Commercials on air each month</h3><div class="cg-lg"><span><i class="d"></i>{E_(C["BRAND"])} spots</span><span><i></i>Dealer ads and short cuts</span></div></div><div class="cg-m">{bars}</div>'
 f'<figcaption>{E_(C["AIR_NOTE"])} The busiest month for dealer ads is {dict(zip(MON,["January","February","March","April","May","June","July","August","September","October","November","December"]))[peak[0]]}: {peak[2]} of them were on air.</figcaption></figure>')

# breakdowns (storyboards from the report data)
SB={s['yt']:s for s in D['STORYBOARDS']}
sbo='<div class="vr-sb">'
for k,vid in enumerate(C['BREAK_IDS'],1):
    sb=SB[vid]; o=ALL[vid]; dur=sb['dur']; bs=sb['beats']; segs=''
    for j,(t,tc,txt) in enumerate(bs):
        end=bs[j+1][0] if j+1<len(bs) else dur
        segs+=f'<i style="left:{t/dur*100:.2f}%;width:calc({(end-t)/dur*100:.2f}% - 3px)" class="{"a" if j%2 else ""}"></i>'
    beats=''.join(f'<li><span class="vr-tc">{tc}</span><span>{E_(txt,quote=False)}</span></li>' for t,tc,txt in bs)
    sbo+=f'<article class="vr-sbi"><div class="vr-sbi-v">{yt(o)}</div><div class="vr-sbi-b"><div class="vr-sbi-n disp">{k:02d}</div><h3>{E_(sb["title"],quote=False)}</h3><div class="vr-sbi-m">{E_(meta(o))} · {E_(air(o["fs"],o["ls"]))}</div><div class="vr-tl" aria-hidden="true">{segs}</div><ol class="vr-beats">{beats}</ol><p class="vr-pr"><b>The principle</b>{E_(sb["principle"],quote=False)}</p></div></article>'
s_break=sec('breakdowns','Breakdowns','How three commercials are built, second by second',key(C['BREAK_KEY'])+sbo+'</div>')

# dealers
dtop=sorted([o for o in items.values() if o['cat']=='dealer'],key=lambda o:-(o['v'] or 0))[:4]
s_deal=sec('dealers','Dealer commercials','Dealer commercials: Deere runs its dealers’ ads',key(F(C['DEALER_KEY']))+scard(C['DEALER_CARD'])+ul(C['DEALER_POINTS'])+
 '<h3 class="disp">The most watched dealer commercials</h3><div class="vr-watch-g vr-g4">'+''.join(card(o,False) for o in dtop)+'</div>')
# channel spots
s_ch=sec('channel','On the channel','Brand spots and creator collaborations on @JohnDeere',key(C['CHANNEL_KEY'])+scard(C['CHANNEL_CARD'])+
 '<div class="vr-gal cg-gal cg-static">'+''.join(card(CH[k]) for k in C['CHANNEL_IDS'])+'</div>')
# slogan
s_sl=sec('slogan','The slogan','“Nothing Runs Like a Deere” in the 2026 commercials',scard(C['SLOGAN_CARD'])+''.join(f'<p>{inline(x)}</p>' for x in C['SLOGAN_TEXT'])+
 '<div class="vr-watch-g vr-g2 cg-two">'+''.join(card(ALL[k]) for k in C['SLOGAN_IDS'])+'</div>')
# campaigns
tb='<div class="vr-tw"><table class="vr-t"><thead><tr><th scope="col">Year</th><th scope="col">Campaign</th><th scope="col">Who made it</th><th scope="col">What is known</th></tr></thead><tbody>'+''.join(f'<tr><th scope="row">{E_(a)}</th><td>{E_(b,quote=False)}</td><td>{E_(c,quote=False)}</td><td>{E_(d,quote=False)}</td></tr>' for a,b,c,d in C['CAMPAIGNS'])+'</tbody></table></div>'
s_camp=sec('campaigns','Campaigns and TV',f'{C["BRAND"]} advertising campaigns, 2021–2026',key(C['CAMPAIGN_KEY'])+tb+'<h3 class="disp">TV commercials per iSpot</h3>'+ul(C['TV_POINTS']))
# faq
FAQ=[(q,F(a)) for q,a in C['FAQ']]
s_faq=sec('faq','FAQ',f'{C["BRAND"]} commercials: questions people ask',''.join(f'<details class="vr-faq"><summary><h3>{E_(q)}</h3></summary><p>{E_(a,quote=False)}</p></details>' for q,a in FAQ))
s_m=sec('methodology','Methodology','How we collected the commercials',ul(C['METHOD']))
NAV=[('all','All commercials'),('air-dates','Air dates'),('breakdowns','Breakdowns'),('dealers','Dealer ads'),('channel','Brand spots and creators'),('slogan','The slogan'),('campaigns','Campaigns and TV'),('faq','FAQ'),('methodology','Methodology')]
toc=''.join(f'<a href="#{i}">{E_(l)}</a>' for i,l in NAV)
MORE=(f'<div class="cg-next"><div><span class="chip">Full report</span><h2 class="disp">How {E_(C["BRAND"])} plans its video, not just its ads</h2><p>The {E_(C["BRAND"])} video marketing report covers a year of YouTube, Instagram, LinkedIn and TikTok: what the brand promotes, what earns views organically, how the videos are made and what B2B marketers can copy.</p><a class="btn btn-dark" href="/research/{C["REPORT"]}/">Read the {E_(C["BRAND"])} report</a></div>'
      f'<div><span class="chip">Your brief</span><h2 class="disp">Want a commercial like these?</h2><p>Save any commercial to your brief with the ♡ button in the video window, add notes and send the brief to top corporate video studios.</p><a class="btn btn-ghost" href="/my-brief/">Open My brief</a></div></div>')

# ---------- head, schema, js ----------
URL=f"https://topcorporatevideoproduction.com/commercials/{C['SLUG']}/"
def iso(s): return f'PT{int(s)//60}M{int(s)%60}S'
vlist=[ALL[k] for k in ids]+[CH[k] for k in C['CHANNEL_IDS']]
ld={"@context":"https://schema.org","@graph":[
 {"@type":"CollectionPage","name":C['H1'],"description":F(C['DESC']),"url":URL,"inLanguage":"en-US","dateModified":"2026-12-09","isPartOf":{"@id":"https://topcorporatevideoproduction.com/#website"},"publisher":{"@id":"https://topcorporatevideoproduction.com/#organization"},"mainEntity":{"@id":URL+"#list"}},
 {"@type":"ItemList","@id":URL+"#list","name":F(C['TITLE']),"numberOfItems":len([x for x in vlist if x['pub']]),"itemListElement":[{"@type":"ListItem","position":i+1,"item":{"@type":"VideoObject","name":o['t'],"description":o['desc'] or f"{C['BRAND']} commercial by {o['au']}, {o['d']}"+(f", shown in the US {air(o['fs'],o['ls'])}" if o['fs'] else '')+'.',"thumbnailUrl":f"https://i.ytimg.com/vi/{o['id']}/hqdefault.jpg","uploadDate":o['pub'],"duration":iso(o['dur']),"embedUrl":f"https://www.youtube.com/embed/{o['id']}","contentUrl":f"https://www.youtube.com/watch?v={o['id']}",**({"interactionStatistic":{"@type":"InteractionCounter","interactionType":{"@type":"WatchAction"},"userInteractionCount":o['v']}} if o['v'] else {})}} for i,o in enumerate([x for x in vlist if x['pub']])]},
 {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Ranking","item":"https://topcorporatevideoproduction.com/"},{"@type":"ListItem","position":2,"name":"Research","item":"https://topcorporatevideoproduction.com/research/"},{"@type":"ListItem","position":3,"name":f"{C['BRAND']} video marketing strategy","item":f"https://topcorporatevideoproduction.com/research/{C['REPORT']}/"},{"@type":"ListItem","position":4,"name":f"{C['BRAND']} commercials","item":URL}]},
 {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}]}
head=ref[:ref.index('<title>')]
tailhead=ref[ref.index('<link rel="icon"'):ref.index('</head>')]
tailhead=re.sub(r'<script src="/assets/(mybrief|bpick)\.js[^>]*></script>\n?','',tailhead)
CSS=open(os.path.join(HERE,'page.css')).read()+open(os.path.join(HERE,'gallery.css')).read()
T=F(C['TITLE'])
page=f'''{head}<title>{E_(T)}</title>
<meta name="description" content="{E_(F(C['DESC']))}">
<link rel="canonical" href="{URL}">
<meta property="og:type" content="website"><meta property="og:url" content="{URL}"><meta property="og:title" content="{E_(T)}"><meta property="og:description" content="{E_(F(C['DESC']))}"><meta property="og:site_name" content="Top Corporate Video Productions"><meta property="og:image" content="https://i.ytimg.com/vi/{C['HERO_ID']}/hqdefault.jpg">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
{tailhead}<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@300&display=swap" rel="stylesheet">
<style>
{CSS}
</style>
</head>
<body>
{HEADER}
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Ranking</a> / <a href="/research/">Research</a> / <a href="/research/{C['REPORT']}/">{E_(C['BRAND'])}</a> / Commercials</nav>
<div class="vr cg">
{hero}
<div class="vr-toc"><nav aria-label="Page sections">{toc}</nav></div>
<div class="vr-grid"><article class="vr-main">
{s_all}
{s_air}
{s_break}
{s_deal}
{s_ch}
{s_sl}
{s_camp}
{s_faq}
{MORE}
{s_m}
</article></div>
</div>
</div>
{FOOTER}'''
PD={k:[o['t'],meta(o)+(' · unlisted' if o['unl'] else ''),(o['hq'][:110] if o['hq'] else ''),(('Shown in the US '+air(o['fs'],o['ls'])) if o['fs'] else (f'Published {day(o["pub"])}, {o["pub"][:4]}' if o['pub'] else ''))] for k,o in ALL.items()}
js='''<script>window.VR_V='''+json.dumps(PD,ensure_ascii=False).replace('</','<\\/')+''';</script>
<script>
(function(){var V=window.VR_V||{},BRAND='''+json.dumps(C['BRAND'])+''';
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
document.addEventListener('click',function(e){var a=e.target.closest('[data-k]');if(!a){var c=e.target.closest('.vr-wc');if(c&&!e.target.closest('a,button'))a=c.querySelector('[data-k]');}
  if(!a||!window.tcvpModal)return;var id=a.getAttribute('data-k'),v=V[id];if(!v)return;e.preventDefault();e.stopPropagation();
  var el=document.createElement('div');el.className='vinfo';var u='https://www.youtube.com/watch?v='+id,em='https://www.youtube.com/embed/'+id+'?autoplay=1&rel=0';
  el.innerHTML='<div class="vi-top"><div><div class="vi-basis" style="font-size:13px">'+BRAND+' commercial'+(v[3]?' · '+esc(v[3]):'')+'</div></div><div class="vi-actions"><a class="btn btn-ghost" href="'+u+'" target="_blank" rel="noopener">Watch on YouTube ↗</a></div></div><div class="vi-title">'+esc(v[0])+'</div><div class="vi-meta">'+esc(v[1])+'</div>'+(v[2]?'<div class="vi-note">First words: “'+esc(v[2])+'”</div>':'');
  if(window.tcvpShortlist){var ac=el.querySelector('.vi-actions');ac.insertBefore(tcvpShortlist.button({k:'x:yt:'+id,t:v[0],c:BRAND,d:'',sn:BRAND,th:'https://i.ytimg.com/vi/'+id+'/hqdefault.jpg',em:em,u:u}),ac.firstChild);}
  window.tcvpModal.open(em,v[0],el);try{window.gtag&&gtag('event','commercial_open',{id:id,brand:BRAND});}catch(_){}} ,true);
var bar=document.querySelector('.vr-filter'),gal=document.querySelector('.cg-gal'),more=document.querySelector('.vr-more button');
if(gal){var step=+gal.getAttribute('data-step')||12,lim=step,flt='';
  function apply(){var n=0,t=0;gal.querySelectorAll('.vr-wc').forEach(function(c){var ok=!flt||c.getAttribute('data-cat')===flt;if(ok)t++;c.hidden=!(ok&&n<lim);if(ok&&n<lim)n++;});if(more){more.parentNode.hidden=t<=n;more.textContent='Load more commercials ('+(t-n)+' left)';}}
  if(bar)bar.addEventListener('click',function(e){var b=e.target.closest('[data-f]');if(!b)return;flt=b.getAttribute('data-f');lim=step;bar.querySelectorAll('[data-f]').forEach(function(x){x.classList.toggle('on',x===b);});apply();});
  if(more)more.addEventListener('click',function(){lim+=step;apply();});apply();}
var links=[].slice.call(document.querySelectorAll('.vr-toc a'));if(!('IntersectionObserver' in window))return;var map={};links.forEach(function(a){map[a.getAttribute('href').slice(1)]=a});var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){links.forEach(function(a){a.classList.remove('on')});var a=map[en.target.id];if(a){a.classList.add('on');var n=a.parentNode;n.scrollLeft=a.offsetLeft-n.clientWidth/2+a.clientWidth/2}}})},{rootMargin:'-20% 0px -70% 0px'});document.querySelectorAll('.vr-sec').forEach(function(s){io.observe(s)});})();
</script>'''
page=page.replace('</body>',js+'\n</body>')
page=re.sub(r'site\.js\?v=\d+','site.js?v=%d'%int(time.time()),page)
OUT=os.path.join(SITE,'commercials',C['SLUG']); os.makedirs(OUT,exist_ok=True); open(os.path.join(OUT,'index.html'),'w').write(page)
print(len(page),'bytes;',len(items),'ads +',len(CH),'channel videos; faq',len(FAQ))
