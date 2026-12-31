# Builds videos.json (page data) and passport entries from the research DB export (deloitte_videos.json).
import json,re
rows=json.load(open('deloitte_videos.json'))
ADS=set(open('i3_ids_full.txt').read().split())   # YouTube ids found in the Google ad library (Deloitte LLP, US)
# not analyzed by Gemini: unlisted ads (views read from the watch pages, Dec 31, 2026; the three tolling ads block embedding and are left out)
# and public videos named in the report (sections 1, 6, 8); views from the Dec 3, 2026 snapshot
EXTRA=[('Gw4R2MvEcAQ','ad','Government technology: let’s build it, together.',29,1958253,23),('YQ55TqES1ko','ad','Government technology: smarter systems, stronger services',27,1626694,17),
('yEviDABcvGs','ad','Government technology: data that connects',30,1534656,25),('EU_9sUyq1sQ','ad','Government technology: we build for everyone',30,1515812,22),
('LOg1toKochc','ad','Government technology: data that connects (second cut)',29,401985,1),('TRHs2BDsm1s','ad','How can AI help you secure a brighter future for all Americans?',26,884217,1),
('N_d8iig5T84','ad','How can AI improve our public services?',24,73098,0),('LzQiTFmLoPM','ad','How do you best prepare your team to use AI?',25,22501,2),
('Jfz-Sl5uirY','yt:DeloitteUS','McLaren x Deloitte | On the quest for the biggest prize in motorsport',31,2741,30),('IK9dhF-zD3E','yt:DeloitteUS','Deloitte McLaren Racing Workday Implementation',255,964,6),
('dsrtR9ucNrE','yt:DeloitteUS','Deloitte x Isabeau Levito, Team USA Figure Skater',72,6567,119),('NYxoTn8e83w','yt:Deloitte','The First Effect',31,5538,17),
('HQC03EFzf9k','yt:Deloitte','From Track to Transformation: Deloitte and McLaren’s Winning HR Partnership',255,514,3),('U8V0zWhP8Kk','yt:deloitteinsights','5 trends shaping the retail industry | Retail Industry Global Outlook',237,4590,28)]
for vid,acc,t,d,v,l in EXTRA: rows.append(dict(vid='yt:'+vid,acc=acc,title=t,dur=d,views=v,likes=l,vt='',model='',meta={},hook={},live={},audio={},beats=''))
SITE_T={'ow7i3Kr2lBs':'40 years. 6 industries. An extraordinary journey | CEOrigins Ep1','q3h3R45soc8':'Zora AI by Deloitte: CFO Insights for HPE'}
CH={'yt:DeloitteUS':'@DeloitteUS','yt:DeloitteDigital':'@DeloitteDigital','yt:deloitteinsights':'@deloitteinsights','yt:Deloitte':'@Deloitte (global)','ad':'YouTube ad, unlisted','site':'Embedded on deloitte.com'}
SPON=re.compile(r'mclaren|team usa|first effect|olympi',re.I)
CATS=[('podcast','Marketing Beyond podcast'),('ads','Unlisted YouTube ads'),('practice','Deloitte US practice ads'),('clips','Podcast clips'),('sponsor','Sponsorships'),('insights','Deloitte Insights'),('other','Website and events')]
def mmss(s):
    s=int(s or 0); return (f'{s//3600}:{s%3600//60:02d}:{s%60:02d}' if s>=3600 else f'{s//60}:{s%60:02d}')
def num(n):
    if n is None: return ''
    return f'{n/1e6:.2f}'.rstrip('0').rstrip('.')+'M' if n>=1e6 else (f'{n/1e3:.0f}K' if n>=10000 else f'{n:,}')
def secs(t):
    p=[int(x) for x in re.findall(r'\d+',str(t))][-3:]
    return sum(v*60**k for k,v in enumerate(reversed(p))) if p else 0
VT={'news/announcement':'Announcement','podcast video':'Podcast','how-to/tutorial':'Tutorial','customer story':'Customer story','explainer':'Explainer','event/keynote recording':'Keynote or session','webinar/livestream':'Webinar or live show','product demo':'Product demo','thought leadership/interview':'Interview','brand film/anthem':'Brand spot','social cut/teaser':'Teaser','recruiting/employer brand':'Employer brand'}
BT={'hook':'h','problem':'p','pain point':'p','solution':'s','features':'f','benefits':'b','brand story':'B','how it works':'w','customer story':'u','instructions':'i','proof':'r','story':'t','summary':'m','event recap':'e','humor':'j','product':'d','product demo':'d','demo':'d','call to action':'c','cta':'c'}
out={}; pp={}
for r in rows:
    id=r['vid'][3:]; t=(r['title'] or SITE_T.get(id) or '').strip()
    vt=r['vt'] or ''; ser=' '.join(str(r.get(k) or '') for k in ('series','fmt'))+' '+t
    if r['acc']=='ad': cat='ads'
    elif SPON.search(t): cat='sponsor'
    elif r['acc']=='yt:deloitteinsights': cat='insights'
    elif r['acc']=='yt:DeloitteDigital': cat='podcast' if (r['dur'] or 0)>600 else 'clips'
    elif r['acc']=='yt:DeloitteUS' and (r['views'] or 0)>=10000: cat='practice'
    else: cat='other'
    if not r['dur'] and isinstance(r['meta'],dict): r['dur']=secs(r['meta'].get('duration'))
    for k in ('views','likes','dur','wpm','gpct'):
        try: r[k]=None if r[k] in (None,'','None') else (float(r[k]) if k in('wpm','gpct') else int(float(r[k])))
        except Exception: r[k]=None
    v,l=r['views'],r['likes']; lr=(l/v*100 if v and l is not None else None)
    pr=None if v is None else ('p' if r['acc']=='ad' or id in ADS or (v>=10000 and lr is not None and lr<0.1) else 'o')
    hook=r['hook'] or {}; meta=r['meta'] or {}; live=r['live'] or {}; audio=r['audio'] or {}
    long_=('long' in (r['model'] or ''))
    o=dict(t=t,cat=cat,ch=CH.get(r['acc'],'YouTube'),acc=r['acc'],dur=int(r['dur'] or 0),d=mmss(r['dur']),v=v,vs=num(v),lr=None if lr is None else round(lr,3),pr=pr,vt={'ads':'Short ad','podcast':'Podcast episode','clips':'Podcast clip'}.get(cat) or VT.get(vt,vt) or ('Sponsorship film' if cat=='sponsor' else 'Video'),hk=hook.get('type'),hq=(hook.get('first_5s_verbatim') or '').strip(),face=hook.get('face_in_first_3s'),kind=meta.get('kind'),lang=(meta.get('language') or '')[:2].lower(),fun=r.get('funnel'),ser=(r.get('series') if r.get('series') not in (None,'n/a') else ''),long=long_)
    out[id]=o
    # passport entry in the site's schema
    ppl=(live.get('people') or {}) if isinstance(live,dict) else {}
    cast={'actors':'Actors','employees':'Employees','real people':'Real people','mixed':'Actors + real'}.get(str(ppl.get('type','')).lower(), (str(ppl.get('type')).capitalize() if ppl.get('type') else ''))
    voice={'voice-over':'Voice-over','actors/dialogue':'Dialogue','interviews':'Interviews','presenter':'Presenter','none':'No voice'}.get(r.get('delivery'), (r.get('delivery') or '').capitalize())
    f=[['Length',o['d']],['Format',o['vt']]]
    if cast: f.append(['Cast',cast])
    if voice: f.append(['Voice',voice])
    sh=live.get('shots_total') if isinstance(live,dict) else None
    if sh and o['dur'] and o['dur']<=180: f.append(['Edit pace',f"{round(sh/o['dur']*60)} cuts/min"])
    g=[['Published on',o['ch']]]
    if v is not None: g.append(['Views',f"{v:,} (Dec 2026)"])
    if r['acc']=='ad': g.append(['Promotion','Unlisted; found in the Google ad library. Views read Dec 31, 2026'])
    elif id in ADS: g.append(['Promotion','Found in the Google ad library'])
    if lr is not None: g.append(['Like rate',f"{lr:.2f}%"+(' · promoted' if pr=='p' else ' · organic by our rule')])
    if r.get('aud'): g.append(['Audience',r['aud']])
    if r.get('funnel'): g.append(['Funnel stage',str(r['funnel']).capitalize()])
    mus={'stock_likely':'Stock track (likely)','custom_likely':'Custom track (likely)','none':'No music'}.get(audio.get('music'),'')
    if mus: g.append(['Music',mus+(' · '+audio['music_mood'] if audio.get('music_mood') and audio.get('music')!='none' else '')])
    if r.get('nc') and r['nc'] not in ('n/a','none'): g.append(['Customers named',str(r['nc'])[:90]])
    s=[]
    if meta.get('kind'): s.append(['Kind',{'live_action':'Live action','animation':'Animation','mixed':'Mixed','screen_recording':'Screen recording'}.get(meta['kind'],meta['kind'].replace('_',' ').capitalize())])
    if isinstance(live,dict):
        if live.get('lighting'): s.append(['Light',str(live['lighting']).capitalize()])
        if live.get('locations'): s.append(['Locations',str(len(live['locations']))])
        if (live.get('multicam') or {}).get('present'): s.append(['Cameras','Multi-camera'])
        if live.get('stock_footage_share_pct'): s.append(['Stock footage',f"{live['stock_footage_share_pct']}% of runtime"])
    if r.get('gpct') is not None: s.append(['Graphics',f"{r['gpct']:g}% of runtime"])
    if meta.get('aspect_ratio'): s.append(['Frame',meta['aspect_ratio']])
    tt=[]
    if hook.get('type'): tt.append(['Hook · '+hook['type'],(hook.get('first_5s_visual') or '')[:160]])
    if r.get('nd'): tt.append(['Structure',[str(x).capitalize() for x in r['nd']][:3]])
    if r.get('tone'): tt.append(['Tone',[str(x).capitalize() for x in r['tone']][:3]])
    if r.get('promise'): tt.append(['Promise',' · '.join(str(x).capitalize() for x in r['promise'][:3])])
    if r.get('brand_first') and r['brand_first'] not in ('n/a',''): tt.append(['Reveal','Brand at '+str(r['brand_first'])])
    if r.get('wpm'): tt.append(['Voice pace',f"{r['wpm']:g} words/min"])
    if r.get('cta'): tt.append(['Call to action',str(r['cta']).capitalize()])
    b=[]
    for m in re.finditer(r'"t":"([^"]*)","type":"([^"]*)"',r.get('beats') or ''):
        b.append([secs(m.group(1)),BT.get(m.group(2).lower(),'x')])
    b=[x for x in b if x[0]<=max(o['dur'],1)]
    pp[id]={'f':f[:5],'t':{'g':g,'s':s,'t':tt,'an':1 if meta.get('kind')=='animation' else 0,'ai':0},'b':b if not long_ else [],'l':o['dur'],'c':'','sl':[]}
json.dump(dict(v=out,cats=CATS),open('videos.json','w'),ensure_ascii=False)
json.dump(pp,open('passport_deloitte.json','w'),ensure_ascii=False)
import collections
print(len(out),collections.Counter(o['cat'] for o in out.values()),collections.Counter(o['pr'] for o in out.values()))
