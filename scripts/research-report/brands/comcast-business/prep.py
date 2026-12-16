# Builds videos.json (page data) and passport entries from the research DB export (comcast-business_videos.json).
import json,re
rows=json.load(open('comcast-business_videos.json'))
# unlisted videos that Gemini did not analyze (sections 4, 7, 13); length and views are read from the video pages, Dec 16, 2026
EXTRA=[('Lp7_eTESC0Y','camp2025','Powering the Engine of Modern Business – Anthem :15',15,31023554,'brand film/anthem'),('0g7Y5LOnG8M','camp2025','Powering the Engine of Modern Business – PGA :15',15,290422,'brand film/anthem'),('h4-jyUdd2WI','ad','Reliability Machine (social media version)',15,586,'brand film/anthem'),('73nmimHecpY','site','My Account Overview',87,21167,'how-to/tutorial'),('q_kVnVMu0cs','site','Dedicated Internet Snapshot',101,121,'explainer')]
for vid,acc,t,d,v,vt in EXTRA: rows.append(dict(vid='yt:'+vid,acc=acc,title=t,dur=d,views=v,likes=None,vt=vt,model='',meta={},hook={},live={},audio={},beats=''))
# readable titles of the ad videos (YouTube has two or three videos under one title)
T={"VlltL_WgOz8":"Does It All","wTIvSeAxV_8":"Does It All (vertical)","w5mf3Pmu3Vo":"Total Solutions Advantage (vertical)","I-lJVqRirgQ":"Reliability Machine","_R1wD8IgfWg":"Reliability Machine (vertical)","o5K0sxbjuiA":"Reliability Machine (square)","Sufhcx5EY8c":"Five-Year Price Lock"}
CH={'yt:ComcastBusiness':'@ComcastBusiness','ad':'YouTube ad, unlisted','camp2025':'@ComcastBusiness, unlisted','site':'Unlisted, on business.comcast.com'}
TV={'xJ0aK7PIIbM','qx8My78uK2s','ydwPnQLlRq0','fJPNXwcNjaQ','Vc1rzu9x08A'}
CATS=[('tv','TV commercials with Liev Schreiber'),('ads','YouTube ads, unlisted'),('camp2025','2025 campaign, unlisted'),('stories','Customers and partners'),('cyber','Cybersecurity expertise'),('site','On the website')]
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
    id=r['vid'][3:]; t=(r['title'] or T.get(id) or '').strip(); t=t
    vt=r['vt'] or ''; ser=' '.join(str(r.get(k) or '') for k in ('series','fmt'))+' '+t
    if id in TV: cat='tv'
    elif r['acc']=='ad': cat='ads'
    elif r['acc'] in ('camp2025','site'): cat=r['acc']
    elif re.search(r'conversation|coffee|jefferson|giants',t,re.I): cat='stories'
    else: cat='cyber'
    if not r['dur'] and isinstance(r['meta'],dict): r['dur']=secs(r['meta'].get('duration'))
    for k in ('views','likes','dur','wpm','gpct'):
        try: r[k]=None if r[k] in (None,'','None') else (float(r[k]) if k in('wpm','gpct') else int(float(r[k])))
        except Exception: r[k]=None
    v,l=r['views'],r['likes']; lr=(l/v*100 if v and l is not None else None)
    pr='o' if r['acc']=='yt:ComcastBusiness' else None  # likes are hidden: the rule is a reach threshold (10K) and flags none of the 15 public videos; ads are labeled as ads
    hook=r['hook'] or {}; meta=r['meta'] or {}; live=r['live'] or {}; audio=r['audio'] or {}
    long_=('long' in (r['model'] or ''))
    o=dict(t=t,cat=cat,ch=CH.get(r['acc'],'YouTube'),acc=r['acc'],dur=int(r['dur'] or 0),d=mmss(r['dur']),v=v,vs=num(v),lr=None if lr is None else round(lr,3),pr=pr,vt={'tv':'TV spot','ads':'Short ad','camp2025':'Short spot'}.get(cat) or VT.get(vt,vt),hk=hook.get('type'),hq=(hook.get('first_5s_verbatim') or '').strip(),face=hook.get('face_in_first_3s'),kind=meta.get('kind'),lang=(meta.get('language') or '')[:2].lower(),fun=r.get('funnel'),ser=(r.get('series') if r.get('series') not in (None,'n/a') else ''),long=long_)
    out[id]=o
    # passport entry in the site's schema
    ppl=(live.get('people') or {}) if isinstance(live,dict) else {}
    cast={'actors':'Actors','employees':'Employees','real people':'Real people','mixed':'Actors + real'}.get(str(ppl.get('type','')).lower(), (str(ppl.get('type')).capitalize() if ppl.get('type') else ''))
    voice={'voice-over':'Voice-over','actors/dialogue':'Dialogue','interviews':'Interviews','presenter':'Presenter','none':'No voice'}.get(r.get('delivery'), (r.get('delivery') or '').capitalize())
    f=[['Length',o['d']],['Format',o['vt']]]
    if id=='jPLNRCeA02Q': cast='Employees'  # the Gemini label says actors; on screen is the hospital's executive
    if cast: f.append(['Cast',cast])
    if voice: f.append(['Voice',voice])
    sh=live.get('shots_total') if isinstance(live,dict) else None
    if sh and o['dur'] and o['dur']<=180: f.append(['Edit pace',f"{round(sh/o['dur']*60)} cuts/min"])
    g=[['Published on',o['ch']]]
    if v is not None: g.append(['Views',f"{v:,} (Dec 2026)"])
    if r['acc']=='yt:ComcastBusiness': g.append(['Promotion','Below the 10K reach threshold; likes are hidden'])
    elif r['acc']=='ad': g.append(['Promotion','Ad from the Google ad library; views include ad impressions'])
    elif r['acc']=='camp2025': g.append(['Promotion','Probably an ad (hypothesis); not found in the Google library' if id=='Lp7_eTESC0Y' else 'Unlisted; we did not establish whether it ran as an ad'])
    if lr is not None: g.append(['Like rate',f"{lr:.2f}%"])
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
json.dump(pp,open('passport_comcast-business.json','w'),ensure_ascii=False)
import collections
print(len(out),collections.Counter(o['cat'] for o in out.values()),collections.Counter(o['pr'] for o in out.values()))
