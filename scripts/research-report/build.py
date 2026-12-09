import re,html,json,os,runpy,sys
sys.dont_write_bytecode=True
HERE=os.path.dirname(os.path.abspath(__file__))
SITE=os.path.abspath(os.path.join(HERE,'..','..'))
BR=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else os.path.join(HERE,'brands','aws'))
D=runpy.run_path(os.path.join(BR,'data.py'))
sys.path.insert(0,HERE)
import series
CRUMB=next(b for k,b,sl,*_ in series.SERIES if sl==D['SLUG'])+' video marketing strategy'
import tempfile
os.chdir(tempfile.mkdtemp())
S=runpy.run_path(os.path.join(HERE,'scenes.py'))
os.chdir(BR)
ref=open(SITE+'/video-production-rfp-template/index.html').read()
HEADER=ref[ref.index('<div class="page">'):ref.index('<nav class="crumbs"')]
FOOTER=ref[ref.index('<footer'):]
E_=html.escape
pp,po,pn,chip,UB=S['pp'],S['po'],S['pn'],S['chip'],S['UB']
def fix(s): return s.replace('min-width: 1000px','min-width: 860px')
def between(s,a,b): i=s.index(a); return s[i:s.index(b,i)+len(b)]
SC_TL=fix(between(S['tl'],'<figure','</figure>'))
SC_VAL=fix(between(S['val'],'<figure','</figure>'))
st=S['story']; i=st.index('<div style="position: relative; min-width: 1000px; aspect-ratio: 1264 / 620'); j=st.index('<div role="group" aria-label="Storyboard"')
SC_CREW=fix(st[i:j].rstrip()); SC_CREW=SC_CREW[:SC_CREW.rindex('</div>')]
# crew scene: drop the duplicated heading text (section header carries it), keep stats
SC_CREW=re.sub(r'<span style="display: inline-block; padding: 0\.450cqw[^>]*>Creative · 8 storyboards</span>\n','',SC_CREW)
SC_CREW=SC_CREW.replace('<h2 style="margin: 0;','<p style="margin: 0;').replace('frame by frame</h2>','frame by frame</p>')
SC_VAL=SC_VAL.replace('<h2 style="margin: 0;','<p style="margin: 0;').replace('The middle loses.</h2>','The middle loses.</p>')
SC_TL=re.sub(r'<p style="margin: 0; font-size: 1\.250cqw[^>]*>AWS starts buying reach.*?</p>\n','',SC_TL)
SC_TL=SC_TL.replace('<h2 style="margin: 0;','<p style="margin: 0;').replace('paid warm-up</h2>','paid warm-up</p>')
WEAVE=S['weave']

def inline(t):
    t=E_(t,quote=False)
    t=re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)',r'<a href="\2" rel="noopener">\1</a>',t)
    t=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t)
    return t
IC=S['g']['IC']; badge=S['g']['badge']
def screen(kind,paid):
    base='position:relative;flex:none;box-sizing:border-box;border:2px solid #1C0A45;overflow:hidden;background-color:#fff;'
    hatch='background-image:repeating-linear-gradient(45deg,#B9A9FF 0 2px,transparent 2px 7px);'
    dims={'16:9':(150,84,6),'9:16':(48,84,8),'1:1':(84,84,6),'web':(112,84,6),'sport':(150,84,6),'twitch':(150,84,6),'empty':(48,84,8)}[kind]
    w,h,r=dims; inner=''
    if paid is not None:
        inner=f'<i style="position:absolute;left:0;right:0;bottom:0;height:{paid}%;background:#5B3BEB"></i><i style="position:absolute;left:0;right:0;top:0;height:{100-paid}%;background:#B9A9FF;border-bottom:2px solid #1C0A45"></i>'; hatch=''
    if kind=='web': inner='<i style="position:absolute;left:0;right:0;top:0;height:12px;background:#1C0A45"></i><i style="position:absolute;left:10px;top:22px;width:40px;height:24px;background:#5B3BEB;border-radius:3px"></i>'
    if kind=='sport': inner='<i style="position:absolute;left:8px;bottom:8px;padding:0 8px;height:22px;background:#1C0A45;color:#fff;font:600 11px/22px Inter,sans-serif;border-radius:4px;font-style:normal">Goal prob. 2%</i>'
    if kind=='twitch': inner='<i style="position:absolute;right:0;top:0;bottom:0;width:40px;background:#fff;border-left:2px solid #1C0A45"></i>'
    if kind=='empty': return f'<span aria-hidden="true" style="flex:none;width:{w}px;height:{h}px;box-sizing:border-box;border:2px dashed #7A6BA8;border-radius:{r}px"></span>'
    return f'<span aria-hidden="true" style="{base}{hatch}width:{w}px;height:{h}px;border-radius:{r}px">{inner}</span>'
def platforms():
    o='<div class="vr-legend">'+pp('Promoted')+po('Organic')+'<span class="vr-nm"><i></i>Not measurable</span><span class="vr-legend-note">Each screen is drawn in the platform’s own frame. The fill shows the share of views that came from promoted videos.</span></div><div class="vr-plat">'
    for ic,name,num,unit,body,(kind,paid),cap in D['PLATFORMS']:
        o+=f'<article class="vr-pc"><div class="vr-pc-h">{badge(IC[ic])}<h3>{E_(name)}</h3></div><div class="vr-pc-s">{screen(kind,paid)}<span>{E_(cap)}</span></div><div class="vr-pc-n disp">{E_(num)}</div><div class="vr-pc-u">{E_(unit)}</div><p>{E_(body,quote=False)}</p></article>'
    return o+'</div>'
VID=json.load(open('videos.json')); VV=VID['v']
# one version per spot: drop shorter cut-downs and re-uploads of the same title
_g={}
for _k,_o in VV.items(): _g.setdefault(re.sub(r'\s*\((?:JP TV )?\d+ ?s(?:ec)?[^)]*\)','',_o['t']).strip().lower(),[]).append((_o['dur'] or 0,_o['v'] or 0,_k))
for _l in _g.values():
    for _x in sorted(_l,reverse=True)[1:]: VV.pop(_x[2])
def yt_old(id,title):
    return f'<button type="button" class="vr-yt" data-yt="{id}" aria-label="Play video: {E_(title)}"><img src="https://i.ytimg.com/vi/{id}/hqdefault.jpg" alt="" loading="lazy" width="480" height="360"><span class="vr-play" aria-hidden="true"></span></button>'
def yt(id,title=None):
    o=VV[id]
    return f'<a class="vr-yt" href="https://www.youtube.com/watch?v={id}" target="_blank" rel="noopener nofollow" data-k="{id}" aria-label="Play video: {E_(o["t"])}"><img src="https://i.ytimg.com/vi/{id}/hqdefault.jpg" alt="{E_(o["t"])}" loading="lazy" width="480" height="360" referrerpolicy="no-referrer"><span class="vr-play" aria-hidden="true"></span><span class="vr-dur">{o["d"]}</span></a>'
def vmeta(id):
    o=VV[id]; return ' · '.join(x for x in [o['ch'],o['d'],(o['vs']+' views' if o['vs'] else '')] if x)
def vcard(id,extra=''):
    o=VV[id]; return f'<article class="vr-wc" data-cat="{o["cat"]}">{yt(id)}<h4>{E_(o["t"],quote=False)}</h4><p>{E_(vmeta(id))}{extra}</p></article>'
_used=set()
def pick(fn,n,key=None,fresh=True):
    c=[k for k,o in VV.items() if fn(k,o) and not (fresh and k in _used)]
    c.sort(key=key or (lambda k:-(VV[k]['v'] or 0)))
    c=c[:n]
    if fresh and len(c)<n:
        m=[k for k,o in VV.items() if fn(k,o) and k not in c]; m.sort(key=key or (lambda k:-(VV[k]['v'] or 0))); c+=m[:n-len(c)]
    _used.update(c); return c
def vrow(ids,cls=''):
    return f'<div class="vr-watch-g {cls}">'+''.join(vcard(i) for i in ids)+'</div>'
MAIN=lambda k,o:o['acc']=='yt:amazonwebservices'
ORG=lambda k,o:MAIN(k,o) and o['pr']=='o' and not o['long']
def formats():
    F=[('Brand spot',['AJ4GEXXtlGM','9QTr7GxwI4M','3eOMTDFwArA','S2SwAOziwD4']),('Product advertising with humor (Quick)',['X93DOtA7dpA','mluCuO9dL8k','5SrEI09kKBo']),('Customer story',['-X9CV9z2ty4']+pick(lambda k,o:o['cat']=='stories' and MAIN(k,o) and k!='-X9CV9z2ty4',3)),('Hosted series (Cloud Report and others)',['9hdjiFQV2rU','NtJuFSOcZfk','c9kcdDJKqBs','oLLmYXP6pcc']),('Explainer and demo',['-RXS0C9nrKU','nbVJU3Egxbc']+pick(lambda k,o:o['cat']=='explainers' and MAIN(k,o) and k not in ('-RXS0C9nrKU','nbVJU3Egxbc'),2))]
    o='<div class="vr-fx">'
    for name,ids in F: o+=f'<section class="vr-fxr"><h4 class="disp">{E_(name)}</h4>{vrow(ids,"vr-g4")}</section>'
    return o+'<p class="vr-fxn">The 6-second LinkedIn ads and the vertical social videos are not on YouTube, so they have no player here.</p></div>'
HOOKS=[('bold claim',['0MEVT3Dyel8']),('pain point',['cgasBeoaYyc']),('host intro',['Cwjvn99FtlE']),('question',['NtJuFSOcZfk']),('humor',['zb8TdNJhZCk','mluCuO9dL8k'])]
def hooks(items):
    o='<div class="vr-hk">'
    for (hk,seed),x in zip(HOOKS,items):
        t,rest=lead(x); ids=seed+pick(lambda k,o:o['hk'] in ((hk,'problem') if hk=='pain point' else (hk,)) and k not in seed,3-len(seed),key=lambda k:(VV[k]['long'],-(VV[k]['v'] or 0)))
        o+=f'<article class="vr-hkc"><div class="vr-hkt"><h4 class="disp">{inline(t)}</h4><p>{inline(rest)}</p></div>{vrow(ids,"vr-g3")}</article>'
    return o+'</div>'
def organic_examples():
    R=[('Product announcement',lambda k,o:ORG(k,o) and re.match(r'(Introducing|Meet AWS|Announcing)',o['t'])),('Animated explainer / demo',lambda k,o:ORG(k,o) and o['cat']=='explainers' and o['kind']=='animation'),('Customer story',lambda k,o:ORG(k,o) and o['cat']=='stories'),('How-to (Knowledge Center and others)',lambda k,o:ORG(k,o) and o['cat']=='howto' and o['lang']=='en'),('Brand and social video',lambda k,o:ORG(k,o) and o['vt'] in ('Brand spot','Teaser','Employer brand')),('Opens with the viewer’s pain or problem',lambda k,o:ORG(k,o) and o['hk'] in ('pain point','problem')),('Opens with a logo or “brand presents”',lambda k,o:ORG(k,o) and o['hk'] in ('logo/brand open','brand open')),('Face on screen in the first 3 seconds',lambda k,o:ORG(k,o) and o['face'] is True),('No face in the first 3 seconds',lambda k,o:ORG(k,o) and o['face'] is False),('How-tos in Japanese and Spanish',lambda k,o:ORG(k,o) and o['lang'] in ('ja','es'))]
    o='<div class="vr-ox"><h4 class="disp">Examples for each row of the table</h4><div class="vr-oxg">'
    for name,fn in R:
        ids=pick(fn,2)
        if ids: o+=f'<section><h5>{E_(name)}</h5>{vrow(ids,"vr-g2")}</section>'
    return o+'</div></div>'
def gallery():
    cnt={}
    for o in VV.values(): cnt[o['cat']]=cnt.get(o['cat'],0)+1
    chips=f'<button type="button" class="chip on" data-f="">All videos <span class="muted">{len(VV)}</span></button>'+''.join(f'<button type="button" class="chip" data-f="{c}">{E_(n)} <span class="muted">{cnt[c]}</span></button>' for c,n in VID['cats'] if cnt.get(c))
    order={c:i for i,(c,_) in enumerate(VID['cats'])}
    ids=sorted(VV,key=lambda k:(order[VV[k]['cat']],-(VV[k]['v'] or 0)))
    catn=dict(VID['cats'])
    cards=''.join(vcard(i,f'<span class="vr-tag">{E_(catn[VV[i]["cat"]])}</span>') for i in ids)
    return f'<p class="vr-gal-i">{len(VV)} AWS videos on YouTube that we broke down for this report, one version per spot. Click any video to play it and see its passport: format, length, hook, structure and story beats.</p><div class="chips vr-filter" role="group" aria-label="Filter by category">{chips}</div><div class="vr-gal" data-step="16">{cards}</div><div class="vr-more"><button type="button" class="btn btn-ghost">Load more videos</button></div>'
def storyboards():
    o='<div class="vr-sb">'
    for sb in D['STORYBOARDS']:
        dur=sb['dur']; segs=''
        bs=sb['beats']
        for k,(t,tc,txt) in enumerate(bs):
            end=bs[k+1][0] if k+1<len(bs) else dur
            segs+=f'<i style="left:{t/dur*100:.2f}%;width:calc({(end-t)/dur*100:.2f}% - 3px)" class="{"a" if k%2 else ""}"></i>'
        beats=''.join(f'<li><span class="vr-tc">{tc}</span><span>{E_(txt,quote=False)}</span></li>' for t,tc,txt in bs)
        if not sb['yt']: continue
        vid=yt(sb['yt'])
        o+=f'''<article class="vr-sbi"><div class="vr-sbi-v">{vid}</div><div class="vr-sbi-b"><div class="vr-sbi-n disp">{sb['n']}</div><h4>{E_(sb['title'],quote=False)}</h4><div class="vr-sbi-m">{E_(sb['meta'])}</div><div class="vr-tl" aria-hidden="true">{segs}</div><ol class="vr-beats">{beats}</ol><p class="vr-pr"><b>The principle</b>{E_(sb['principle'],quote=False)}</p></div></article>'''
    return o+'</div>'
def videos():
    o='<div class="vr-vg">'
    for id,t,where,what in D['VIDEOS']:
        o+=f'<article class="vr-vc">{yt(id,t)}<h3><a href="https://www.youtube.com/watch?v={id}" rel="noopener">{E_(t,quote=False)}</a></h3><div class="vr-vc-w">{E_(where)}</div><p>{E_(what,quote=False)}</p></article>'
    for u,t,where,what in D['LINKS']:
        o+=f'<article class="vr-vc vr-vc-l"><a class="vr-ext" href="{u}" rel="noopener"><span>{E_(where)}</span><b>Open ↗</b></a><h3><a href="{u}" rel="noopener">{E_(t,quote=False)}</a></h3><div class="vr-vc-w">{E_(where)}</div><p>{E_(what,quote=False)}</p></article>'
    return o+'</div>'
def split(arg):
    lab,txt,pct=arg.split('|'); pct=int(pct)
    return f'<div class="vr-split"><div class="vr-split-h"><b class="disp">{pct}%</b><span><strong>{E_(lab)}.</strong> {E_(txt,quote=False)}</span></div><div class="vr-bar" role="img" aria-label="{pct} percent promoted"><i style="width:{pct}%"></i><u style="width:{100-pct}%"></u></div></div>'
LIKERATE='<div class="vr-lr"><div><span class="vr-lr-l">'+po('Organic')+'</span><div class="vr-lr-b"><i style="width:100%;background:#B9A9FF"></i></div><b class="disp">0.5–1.7%</b><span>like rate at any view count</span></div><div><span class="vr-lr-l">'+pp('Promoted')+'</span><div class="vr-lr-b"><i style="width:3%;background:#5B3BEB"></i></div><b class="disp">0.02–0.04%</b><span>tens of times lower</span></div></div>'


META=json.load(open('imgmeta.json'))
def nstats(stats): return '<div class="vr-sc-n">'+''.join(f'<div><b class="disp">{E_(n)}</b><span>{E_(l,quote=False)}</span></div>' for n,l in stats)+'</div>'
def card(sid):
    c=D['CARDS'][sid]; m=META[c['img']]; over=''
    if 'screen' in m:
        x,y,w,h=m['screen']; x-=.25;y-=.35;w+=.5;h+=.7
        if 'yt' in c:
            id,t=c['yt']; pw=w*m['w']/100; ph=h*m['h']/100
            vw=min(pw,ph*16/9); vh=vw*9/16
            vx=x+(w-vw/m['w']*100)/2; vy=y if 'under' in c else y+(h-vh/m['h']*100)/2
            under=f'<div class="vr-scr-u" style="top:{vh/ph*100:.2f}%"><span>{E_(c["under"])}</span></div>' if 'under' in c else ''
            over=f'<div class="vr-scr" style="left:{x:.2f}%;top:{y:.2f}%;width:{w:.2f}%;height:{h:.2f}%">{under}</div><div class="vr-scr-v" style="left:{vx:.2f}%;top:{vy:.2f}%;width:{vw/m["w"]*100:.2f}%;height:{vh/m["h"]*100:.2f}%">{yt(id,t)}</div>'
        elif 'dark' in c:
            big,lab=c['dark'][:2]; rows=[]
            over=f'<div class="vr-scr vr-scr-d" style="left:{x:.2f}%;top:{y:.2f}%;width:{w:.2f}%;height:{h:.2f}%"><b class="disp">{E_(big)}</b><span>{E_(lab)}</span><ul>'+''.join(f'<li>{E_(r)}</li>' for r in rows)+'</ul></div>'
        elif 'light' in c:
            badge_,big,lab=c['light']
            over=f'<div class="vr-scr-l" style="left:{x:.2f}%;top:{y+1:.2f}%;width:{w:.2f}%;height:{h*0.5:.2f}%"><i>{E_(badge_)}</i><b class="disp">{E_(big)}</b><span>{E_(lab)}</span></div>'
        elif 'meter' in c:
            pct,lab=c['meter']
            over=f'<div class="vr-scr vr-scr-m" style="left:{x:.2f}%;top:{y:.2f}%;width:{w:.2f}%;height:{h:.2f}%"><i style="height:{pct}%"></i><b class="disp">{pct}%</b><span>{E_(lab)}</span></div>'
    cap=''
    cls='vr-sc'+(' vr-sc-wide' if c.get('wide') else '')+(' vr-sc-narrow' if c.get('narrow') else '')
    return f'<figure class="{cls}"><div class="vr-sc-t"><span class="chip">{E_(c["kicker"])}</span><p class="vr-sc-h disp">{E_(c["title"],quote=False)}</p>{nstats(c["stats"])}{cap}</div><div class="vr-sc-pic"><img src="img/{c["img"]}.webp" alt="" loading="lazy" width="{m["w"]}" height="{m["h"]}">{over}</div></figure>'
def building():
    m=META['building']; fl=m['floors']; rows=''
    for k,(name,job,num,lab) in enumerate(D['FLOORS']):
        top=fl[k]; h=fl[k+1]-fl[k]
        rows+=f'<div class="vr-fl-l" style="top:{top:.2f}%;height:{h:.2f}%"><b class="disp">{E_(num)}</b><span>{E_(lab)}</span></div><div class="vr-fl-r" style="top:{top:.2f}%;height:{h:.2f}%"><i>{k+1:02d}</i><div><b>{E_(name)}</b><span>{E_(job,quote=False)}</span></div></div>'
    return f'<figure class="vr-bld"><div class="vr-bld-in" style="aspect-ratio:{m["w"]*3.1:.0f}/{m["h"]}"><img src="img/building.webp" alt="" loading="lazy" width="{m["w"]}" height="{m["h"]}">{rows}</div><figcaption>One building, nine floors: each layer of AWS video has its own audience and job. Left: what we measured on that layer.</figcaption></figure>'
def funnel():
    mx=max(v for _,v in D['FUNNEL']); o=''
    for k,(n,v) in enumerate(D['FUNNEL']):
        w=max(v/mx*100,14); nw=max((D['FUNNEL'][k+1][1]/mx*100 if k+1<len(D['FUNNEL']) else 8),14 if k+1<len(D['FUNNEL']) else 8)
        a=(100-w)/2; bq=(100-nw)/2
        cls=' vr-fn-0' if v==0 else ''
        o+=f'<div class="vr-fn-r{cls}"><div class="vr-fn-s" style="clip-path:polygon({a:.1f}% 0,{100-a:.1f}% 0,{100-bq:.1f}% 100%,{bq:.1f}% 100%)"><b class="disp">{v}</b></div><div class="vr-fn-t"><b>{E_(n)}</b><span>{v} of 47 analyzed videos</span></div></div>'
    return f'<figure class="vr-fn"><img class="vr-fn-a" src="img/mega2.webp" alt="" loading="lazy"><div class="vr-fn-b">{o}</div><img class="vr-fn-c" src="img/coins2.webp" alt="" loading="lazy"><figcaption>Funnel stage of 47 analyzed YouTube videos (Gemini tagging; a hypothesis). The bottom is closed by the link block under the videos, not by video.</figcaption></figure>'
def promises():
    mx=D['PROMISES'][0][1]
    return '<figure class="vr-pb">'+''.join(f'<div><span>{E_(n)}</span><i><u style="width:{v/mx*100:.1f}%"></u></i><b class="disp">{v}</b></div>' for n,v in D['PROMISES'])+'<figcaption>Main promises across 99 analyzed own videos; a video can carry more than one.</figcaption></figure>'
WEBMOCK='<figure class="vr-wm"><div class="vr-wm-p"><div class="vr-wm-bar"><i></i><i></i><i></i></div><div class="vr-wm-b"><div class="vr-wm-h"></div><div class="vr-wm-l"></div><div class="vr-wm-l s"></div><div class="vr-wm-v"><span></span></div><div class="vr-wm-l"></div><div class="vr-wm-l s"></div></div><figcaption><b class="disp">~660K</b><span>visits a month to product pages. A small player sits above the fold, at 3–12% of page height.</span></figcaption></div><div class="vr-wm-p vr-wm-no"><div class="vr-wm-bar"><i></i><i></i><i></i></div><div class="vr-wm-b"><div class="vr-wm-h"></div><div class="vr-wm-l"></div><div class="vr-wm-l s"></div><div class="vr-wm-x">no video</div><div class="vr-wm-l"></div><div class="vr-wm-l s"></div></div><figcaption><b class="disp">~875K</b><span>visits a month to “what is…” pages. Video appears on 2 of about 48.</span></figcaption></div></figure>'
AFTER={'ecosystem':building,'funnel':funnel,'messages':promises,'website':lambda:WEBMOCK}

VT={v[0]:v for v in D['VIDEOS']}
SPORT=re.compile(r'F1|Formula|NFL|NBA|Bundesliga|PGA|sport',re.I)
WSEL={'about':lambda:['AJ4GEXXtlGM','9hdjiFQV2rU','Q-tYIAuv9WI','-X9CV9z2ty4'],
 'ecosystem':lambda:['3Y1G9najGiI','NtJuFSOcZfk']+pick(lambda k,o:o['cat']=='stories' and MAIN(k,o),1)+pick(lambda k,o:o['acc']=='yt:awsdevelopers',1),
 'funnel':lambda:pick(lambda k,o:o['fun']=='awareness' and MAIN(k,o) and o['cat']=='explainers',1)+pick(lambda k,o:o['fun']=='consideration' and MAIN(k,o),2)+pick(lambda k,o:o['fun']=='onboarding/training' and o['acc']=='yt:awsdevelopers',1),
 'volume':lambda:pick(lambda k,o:o['acc']=='yt:awseventschannel',2)+pick(lambda k,o:o['acc']=='yt:awsdevelopers',1)+pick(lambda k,o:o['acc']=='yt:awspartnernetwork',1),
 'numbers':lambda:pick(lambda k,o:o['pr']=='p',4),
 'commercials':lambda:['AJ4GEXXtlGM','3eOMTDFwArA','S2SwAOziwD4','X93DOtA7dpA'],
 'sports':lambda:['9QTr7GxwI4M','mKOpmGjAv2Q']+pick(lambda k,o:SPORT.search(o['t']) and o['cat']!='ads' and k not in ('9QTr7GxwI4M','mKOpmGjAv2Q'),2,fresh=False),
 'youtube-ads':lambda:['mluCuO9dL8k','5SrEI09kKBo','X93DOtA7dpA','bDQboMEGQl0'],
 'youtube':lambda:pick(lambda k,o:o['cat']=='series' and 'Cloud Report' in o['t'],1)+pick(lambda k,o:o['cat']=='series' and 'GenerAIly' in o['t'],1)+pick(lambda k,o:o['cat']=='series' and 'In ' in o['t'][:3],1)+['Q-tYIAuv9WI'],
 'twitch':lambda:pick(lambda k,o:o['cat']=='series' and re.search('GameDay|Rapid|bees|personal trainer',o['t']),4,fresh=False),
 'website':lambda:pick(lambda k,o:o['acc'] is None and o['cat']=='explainers',2)+pick(lambda k,o:o['acc'] is None and o['cat']=='stories',1)+pick(lambda k,o:o['acc'] is None and o['cat']=='keynotes',1),
 'messages':lambda:pick(lambda k,o:o['cat']=='stories' and MAIN(k,o),2)+pick(lambda k,o:o['cat']=='explainers' and MAIN(k,o),2)}
def watch(sid):
    if sid not in WSEL: return ''
    ids=WSEL[sid]()
    return f'<aside class="vr-watch" aria-label="Videos for this section"><div class="vr-watch-h disp">Watch</div>{vrow(ids,"vr-g4")}</aside>'
def volume():
    v=D['VOLUME']
    BIG3='position:absolute;left:6%;top:15.22%;font-family:Unbounded,system-ui,sans-serif;font-weight:300;font-size:24.66cqw;line-height:1;letter-spacing:-0.02em;white-space:nowrap;color:#1C0A45'
    w=f'''<div class="vr-w3" style="position:relative;aspect-ratio:1000/500;container-type:inline-size"><div style="{BIG3}">{v["num"]}</div><img src="img/reel.webp" alt="" style="position:absolute;left:-2%;top:36%;width:22%;height:auto"><img src="img/clap.webp" alt="" style="position:absolute;left:60.5%;top:4%;width:15%;height:auto"><div aria-hidden="true" style="position:absolute;inset:0;clip-path:inset(0 74.85% 0 0)"><div style="{BIG3}">{v["num"]}</div></div><div aria-hidden="true" style="position:absolute;inset:0;clip-path:inset(0 0 0 72.63%)"><div style="{BIG3}">{v["num"]}</div></div><img src="img/cam.webp" alt="" style="position:absolute;left:79%;top:53%;width:21%;height:auto"></div>'''
    return f'<figure class="vr-vol"><div class="vr-vol-l">{w}<figcaption class="disp">{E_(v["cap"])}</figcaption></div><div class="vr-vol-r">{nstats(v["stats"])}</div></figure>'
def lead(x):
    m=re.match(r'^\*\*(.+?)\*\*\s*(.*)$',x,re.S)
    return (m.group(1).strip(),m.group(2).strip()) if m else (None,x)
def keyfindings(items):
    o='<div class="vr-kf">'
    for k,x in enumerate(items):
        n,l=D['KF'][k]; t,rest=lead(x)
        o+=f'<article class="vr-kfc"><div class="vr-kfn"><b class="disp">{E_(n)}</b><span>{E_(l)}</span></div><h4>{inline(t)}</h4><p>{inline(rest)}</p></article>'
    return o+'</div>'
def evolution(items):
    o='<figure class="vr-evo"><img class="vr-evo-d" src="img/drone.webp" alt="" loading="lazy"><div class="vr-evo-g">'
    for k,x in enumerate(items):
        t,rest=lead(x); y,_,q=t.partition(' — ')
        o+=f'<div class="vr-evo-s" style="--k:{k}"><b class="disp">{E_(y)}</b><h4>{inline(q)}</h4><p>{inline(rest)}</p></div>'
    return o+'</div></figure>'
def about_scene(ls):
    P=[lead(x) for x in ls if x.strip()]
    q,who,hard,short,how=P
    return f'''<figure class="vr-ab"><div class="vr-ab-top"><div class="vr-ab-q"><span>{inline(q[0])}</span><p class="disp">{inline(q[1])}</p></div><div class="vr-ab-c"><div><b>{inline(who[0])}</b><p>{inline(who[1])}</p></div><div><b>{inline(hard[0])}</b><p>{inline(hard[1])}</p></div></div></div><img src="img/edit.webp" alt="" loading="lazy" width="1536" height="824"><div class="vr-ab-a"><span>{inline(short[0])}</span><p>{inline(short[1])}</p></div><figcaption><b>{inline(how[0])}</b> {inline(how[1])}</figcaption></figure>'''
def lessons_rows(items):
    P=D['LESSON_IMG']; o='<div class="vr-lr2">'
    for k,x in enumerate(items,1):
        t,rest=lead(x); im=P[k-1]
        o+=f'<article class="vr-lr2c{" ic" if im in ("phone2","coins2","mega2") else ""}"><b class="vr-lr2n disp">{k:02d}</b><div class="vr-lr2t"><h4 class="disp">{inline(t).rstrip(".")}</h4><p>{inline(rest)}</p></div><img src="img/{im}.webp" alt="" loading="lazy"></article>'
    return o+'</div>'
def lessons_scene():
    c=D['LESSONS']
    st=''.join(f'<div><b class="disp">{E_(n)}</b><span>{E_(l)}</span></div>' for n,l in c['stats'])
    return f'<figure class="vr-ph"><img src="img/{c["img"]}.webp" alt="" loading="lazy"><div class="vr-ph-t"><p class="disp">{E_(c["title"])}</p><div class="vr-ph-n">{st}</div></div></figure>'
ABOUT_OPEN='<div class="vr-about"><img src="img/edit.webp" alt="" loading="lazy"><div class="vr-about-t">'
def closer(sid):
    return '</section>'

def table(rows):
    head=[c.strip() for c in rows[0].strip().strip('|').split('|')]
    o='<div class="vr-tw"><table class="vr-t"><thead><tr>'+''.join(f'<th scope="col">{inline(c)}</th>' for c in head)+'</tr></thead><tbody>'
    for r in rows[2:]:
        cells=[c.strip() for c in r.strip().strip('|').split('|')]
        o+='<tr>'+''.join((f'<th scope="row">{inline(c)}</th>' if k==0 else f'<td>{inline(c)}</td>') for k,c in enumerate(cells))+'</tr>'
    return o+'</tbody></table></div>'
def takeaway(t):
    t=t[len('**Key takeaway.**'):].strip()
    m=re.search(r'What to borrow: ',t)
    if m: a,b=t[:m.start()].strip(),t[m.end():].strip(); b=b[0].upper()+b[1:]
    else: a,b=t,None
    o=f'<div class="vr-key"><div class="vr-key-l">Key takeaway</div><p>{inline(a)}</p>'
    if b: o+=f'<div class="vr-borrow"><span>What to borrow</span><p>{inline(b)}</p></div>'
    return o+'</div>'
FAQ=[]
def render(md):
    cur=None; lines=md.split('\n'); out=[]; i=0; secs=[]; open_sec=False; faq=False
    while i<len(lines):
        l=lines[i]
        if not l.strip(): i+=1; continue
        m=re.match(r'## (.+?) \{#([\w-]+)\}$',l)
        if m:
            if open_sec: out.append(closer(cur))
            title,sid=m.group(1),m.group(2); num=None; cur=sid
            mm=re.match(r'(\d+)\. (.+)',title)
            if mm: num,title=mm.group(1),mm.group(2)
            lab=dict(D['NAV'])[sid]
            chiptxt=(f'{int(num):02d} · ' if num else '')+lab
            out.append(f'<section class="vr-sec" id="{sid}"><header class="vr-sh"><span class="chip">{E_(chiptxt)}</span><h2 class="disp">{inline(title)}</h2></header>')
            open_sec=True; i+=1; continue
        if l.startswith('### '): out.append(f'<h3 class="disp">{inline(l[4:])}</h3>'); i+=1; continue
        if l.startswith('::'):
            d=l[2:].strip()
            if d=='platforms': out.append(platforms())
            elif d=='scene valley': out.append('<div class="vr-scene">'+SC_VAL+'</div>')
            elif d=='scene timeline': out.append('<div class="vr-scene">'+SC_TL+'</div>')
            elif d=='scene crew': out.append('<div class="vr-scene">'+SC_CREW+'</div>')
            elif d=='storyboards': out.append(storyboards())
            elif d=='videos': out.append(gallery())
            elif d=='formats': out.append(formats())
            elif d=='organic-examples': out.append(organic_examples())
            elif d=='about-scene': out.append(about_scene(lines[i+1:i+6])); i+=6; continue
            elif d=='likerate': out.append(LIKERATE)
            elif d.startswith('split '): out.append(split(d[6:]))
            elif d=='faq': faq=True
            i+=1; continue
        if faq and l.startswith('Q: '):
            q=l[3:]; a=lines[i+1][3:]; FAQ.append((q,a))
            out.append(f'<details class="vr-faq"><summary><h3>{inline(q)}</h3></summary><p>{inline(a)}</p></details>'); i+=2; continue
        if l.startswith('|'):
            j=i
            while j<len(lines) and lines[j].startswith('|'): j+=1
            out.append(table(lines[i:j])); i=j; continue
        if l.startswith('- '):
            j=i; items=[]
            while j<len(lines) and lines[j].startswith('- '): items.append(lines[j][2:]); j+=1
            if items[0].startswith('**2023'): out.append(evolution(items)); i=j; continue
            if items[0].startswith('**A bold claim'): out.append(hooks(items)); i=j; continue
            if cur not in ('methodology','card') and len(items)>=3 and all(x.startswith('**') for x in items):
                out.append('<div class="vr-ulc">'+''.join('<article><h4>%s</h4><p>%s</p></article>'%(inline(lead(x)[0].rstrip(':')),inline(lead(x)[1])) for x in items)+'</div>'); i=j; continue
            out.append('<ul class="vr-ul">'+''.join(f'<li>{inline(x)}</li>' for x in items)+'</ul>'); i=j; continue
        if re.match(r'\d+\. ',l):
            j=i; items=[]
            while j<len(lines) and re.match(r'\d+\. ',lines[j]): items.append(re.sub(r'^\d+\. ','',lines[j])); j+=1
            if cur=='card': out.append(keyfindings(items)); i=j; continue
            if cur=='lessons':
                out.append(lessons_rows(items)); i=j; continue
            out.append('<ol class="vr-ol">'+''.join(f'<li><div>{inline(x)}</div></li>' for x in items)+'</ol>'); i=j; continue
        if l.startswith('**Key takeaway.**'):
            out.append(takeaway(l))
            if cur=='lessons': out.append(lessons_scene())
            if cur=='volume': out.append(volume())
            if cur in D['CARDS']: out.append(card(cur))
            if cur in AFTER: out.append(AFTER[cur]())
            out.append(watch(cur))
            i+=1; continue
        ml=re.match(r'^\*\*([^*]+?)\.?\*\*\s+(.+)$',l)
        if ml and cur!='methodology' and len(ml.group(1))<40: out.append(f'<div class="vr-lab"><b>{inline(ml.group(1))}</b><p>{inline(ml.group(2))}</p></div>'); i+=1; continue
        out.append(f'<p>{inline(l)}</p>'); i+=1
    if open_sec: out.append(closer(cur))
    return '\n'.join(out)
md='\n'.join(open(f'content/p{k}.md').read() for k in range(1,6))
def _move(md,ids,after):
    parts=re.split(r'(?m)^(?=## )',md); mv=[]; rest=[]
    for p in parts:
        m=re.match(r'## (?:\d+\. )?(.+?) \{#([\w-]+)\}',p)
        if m and m.group(2) in ids: mv.append((ids.index(m.group(2)),re.sub(r'^## \d+\. ','## ',p)))
        else: rest.append(p)
    mv=[p for _,p in sorted(mv)]; out=[]
    for p in rest:
        out.append(p)
        if re.match(r'## .*\{#%s\}'%after,p): out+= [x if x.endswith('\n') else x+'\n' for x in mv]
    return ''.join(out)
md=_move(md,D.get('TOP',[]),'about')
BODY=render(md)
CSS=open(os.path.join(HERE,'page.css')).read()
H=D['HERO']
def stat(n,l,k): return f'<div class="vr-stat"><div class="vr-stat-t">{pp("Promoted") if k=="p" else po("Organic")}</div><b class="disp" style="color:{"#5B3BEB" if k=="p" else "#1C0A45"}">{n}</b><span>{E_(l,quote=False)}</span></div>'
_nav=dict(D['NAV']); _ord=[k for k,_ in D['NAV'] if k not in D.get('TOP',[])]; _ord=_ord[:1]+D.get('TOP',[])+_ord[1:]
toc=''.join(f'<a href="#{i}">{E_(_nav[i])}</a>' for i in _ord)
URL=f"https://topcorporatevideoproduction.com/research/{D['SLUG']}/"
ld={"@context":"https://schema.org","@graph":[
 {"@type":"Article","headline":D['H1'],"description":D['DESC'],"datePublished":"2026-12-07","dateModified":"2026-12-07","inLanguage":"en-US","mainEntityOfPage":URL,"author":{"@type":"Organization","name":"Lava Media","url":"https://lavamedia.us/"},"publisher":{"@id":"https://topcorporatevideoproduction.com/#organization"}},
 {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Ranking","item":"https://topcorporatevideoproduction.com/"},{"@type":"ListItem","position":2,"name":"Research","item":"https://topcorporatevideoproduction.com/research/"},{"@type":"ListItem","position":3,"name":CRUMB,"item":URL}]},
 {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}]}
head=ref[:ref.index('<title>')]
tailhead=ref[ref.index('<link rel="icon"'):ref.index('</head>')]
tailhead=re.sub(r'<script src="/assets/(mybrief|bpick)\.js[^>]*></script>\n?','',tailhead)
_oth=[x for x in series.live() if x[2]!=D['SLUG']]
_i=[x[2] for x in series.SERIES].index(D['SLUG']); _nx=series.SERIES[_i+1] if _i+1<len(series.SERIES) else None
_nxt=('' if not _nx else '<p style="margin:0 0 18px;font-size:17px;color:#3D2C6B">This is report %d of %d. Next in the series: %s</p>'%(_i+1,len(series.SERIES),('<a href="%s">%s video marketing strategy</a>'%(series.url(_nx[2]),E_(_nx[1]))) if _nx[4] else E_(_nx[1])+' (coming soon).'))
MORE=('<div class="related" style="margin:24px 0 96px"><h2 class="disp">More from the B2B video research series</h2>'+_nxt+'<div class="chips">'
 +''.join('<a class="chip" href="%s">%s video marketing strategy</a>'%(series.url(x[2]),E_(x[1])) for x in _oth)
 +'<a class="chip chip-dark" href="/research/">All %d brand reports →</a></div></div>'%len(series.SERIES))
page=f'''{head}<title>{E_(D['TITLE'])}</title>
<meta name="description" content="{E_(D['DESC'])}">
<link rel="canonical" href="{URL}">
<meta property="og:type" content="article"><meta property="og:url" content="{URL}"><meta property="og:title" content="{E_(D['TITLE'])}"><meta property="og:description" content="{E_(D['DESC'])}"><meta property="og:site_name" content="Top Corporate Video Productions">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
{tailhead}<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@300&display=swap" rel="stylesheet">
<style>
{CSS}
</style>
</head>
<body>
{HEADER}
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Ranking</a> / <a href="/research/">Research</a> / {E_(CRUMB)}</nav>
<div class="vr">
<section class="vr-hero">
<div class="vr-hero-l">
<div class="chips"><a class="chip" href="/research/">{E_(D['SERIES'])}</a><span class="chip">{E_(D['PERIOD'])}</span></div>
<h1 class="disp">{E_(D['H1'])}</h1>
<p class="vr-lede">{E_(D['LEDE'])}</p>
<div class="vr-cta"><a class="btn btn-dark" href="#examples">Watch the videos</a><a class="btn btn-ghost" href="#lessons">What to copy</a></div>
<p class="vr-by">{E_(D['BYLINE'])}</p>
</div>
<figure class="vr-hero-r">
{WEAVE}
<div class="vr-bar vr-bar-hero" role="img" aria-label="{H['paid']} percent of views from promoted videos, {100-H['paid']} percent organic"><i style="width:{H['paid']}%"></i><u style="width:{100-H['paid']}%"></u></div>
<figcaption>On YouTube, {pp(H['pp'])} {H['cap_mid']} {po(H['po'])} {H['cap_end']}</figcaption>
</figure>
</section>
<section class="vr-facts" aria-label="Three facts from the report">{''.join(f'<div class="disp">{x}</div>' for x in D['FACTS'])}</section>
<div class="vr-toc"><nav aria-label="Report sections">{toc}</nav></div>
<div class="vr-grid">
<article class="vr-main">
{BODY}
</article>
</div>
{MORE}
</div>
</div>
{FOOTER}'''
PD={k:[o['t'],' · '.join(x for x in [o['vt'],o['ch'],o['d'],(o['vs']+' views' if o['vs'] else ''),('promoted by our rule' if o['pr']=='p' else ('organic by our rule' if o['pr']=='o' else ''))] if x),(o['hq'][:110] if o['hq'] else '')] for k,o in VV.items()}
js='''<script>window.VR_V='''+json.dumps(PD,ensure_ascii=False).replace('</','<\\/')+''';</script>
<script>
(function(){var V=window.VR_V||{};
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
document.addEventListener('click',function(e){var a=e.target.closest('.vr-yt');if(!a){var c=e.target.closest('.vr-wc');if(c&&!e.target.closest('a,button'))a=c.querySelector('.vr-yt');}
  if(!a||!window.tcvpModal)return;var id=a.getAttribute('data-k'),v=V[id];if(!v)return;e.preventDefault();e.stopPropagation();
  var el=document.createElement('div');el.className='vinfo';var u='https://www.youtube.com/watch?v='+id,em='https://www.youtube.com/embed/'+id+'?autoplay=1&rel=0';
  el.innerHTML='<div class="vi-top"><div><div class="vi-basis" style="font-size:13px">AWS video · from the AWS video marketing report</div></div><div class="vi-actions"><a class="btn btn-ghost" href="'+u+'" target="_blank" rel="noopener">Watch on YouTube ↗</a></div></div><div class="vi-title">'+esc(v[0])+'</div><div class="vi-meta">'+esc(v[1])+'</div>'+(v[2]?'<div class="vi-note">First words: “'+esc(v[2])+'”</div>':'');
  if(window.tcvpShortlist){var ac=el.querySelector('.vi-actions'),im=a.querySelector('img');ac.insertBefore(tcvpShortlist.button({k:'x:yt:'+id,t:v[0],c:'AWS',d:'',sn:'AWS',th:im?im.getAttribute('src'):'',em:em,u:u}),ac.firstChild);}
  window.tcvpModal.open(em,v[0],el);try{window.gtag&&gtag('event','report_video_open',{id:id});}catch(_){}} ,true);
var bar=document.querySelector('.vr-filter'),gal=document.querySelector('.vr-gal'),more=document.querySelector('.vr-more button');
if(gal){var step=+gal.getAttribute('data-step')||16,lim=step,flt='';
  function apply(){var n=0,t=0;gal.querySelectorAll('.vr-wc').forEach(function(c){var ok=!flt||c.getAttribute('data-cat')===flt;if(ok)t++;c.hidden=!(ok&&n<lim);if(ok&&n<lim)n++;});if(more){more.parentNode.hidden=t<=n;more.textContent='Load more videos ('+(t-n)+' left)';}}
  if(bar)bar.addEventListener('click',function(e){var b=e.target.closest('[data-f]');if(!b)return;flt=b.getAttribute('data-f');lim=step;bar.querySelectorAll('[data-f]').forEach(function(x){x.classList.toggle('on',x===b);});apply();});
  if(more)more.addEventListener('click',function(){lim+=step;apply();});apply();}
var links=[].slice.call(document.querySelectorAll('.vr-toc a'));if(!('IntersectionObserver' in window))return;var map={};links.forEach(function(a){map[a.getAttribute('href').slice(1)]=a});var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){links.forEach(function(a){a.classList.remove('on')});var a=map[en.target.id];if(a){a.classList.add('on');var n=a.parentNode;n.scrollLeft=a.offsetLeft-n.clientWidth/2+a.clientWidth/2}}})},{rootMargin:'-20% 0px -70% 0px'});document.querySelectorAll('.vr-sec').forEach(function(s){io.observe(s)});})();
</script>'''
page=page.replace('</body>',js+'\n</body>')
import time
page=re.sub(r'site\.js\?v=\d+','site.js?v=%d'%int(time.time()),page)
OUT=os.path.join(SITE,'research',D['SLUG']); os.makedirs(OUT,exist_ok=True); open(os.path.join(OUT,'index.html'),'w').write(page)
print(len(page),'bytes; sections',BODY.count('<section'),'tables',BODY.count('<table'),'faq',len(FAQ))
