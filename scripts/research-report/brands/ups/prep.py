# Builds videos.json (page data) and passport entries from the research DB export (ups_videos.json).
import json,re
rows=json.load(open('ups_videos.json'))
DROP=set()
rows=[r for r in rows if r['vid'][3:] not in DROP]
# unlisted ad uploads carry internal file names on YouTube; readable labels are derived from those names
T={"Cvb1acjYVbs":"UPS Billing Center Tutorial | How to Manage Invoices & Save Time for Your Business","LvcHbmeV6dc":"UPS ad: automotive aftermarket","9jF0MdtA0A4":"UPS ad: automotive aftermarket (vertical)","CGOYSEGqkkE":"UPS ad: urgent documents","0ptRkCzquEU":"UPS ad: manufacturing","CYN46-TrF1A":"UPS ad: urgent documents (second cut)","BowN2dbmU9k":"UPS ad: semiconductors (square)","P0TwcGU-81M":"UPS ad: US exports","5bOVv55qa1s":"UPS Urgent Document Solutions","2BrntkrSyqI":"UPS ad: urgent documents (vertical)","QAN3BI8aE5o":"UPS ad: manufacturing (second cut)","TCJ4KeAZ8jY":"UPS ad: industrial manufacturing","X628UZ2Tv20":"UPS ad: automotive (vertical)","ce-anagvSaE":"UPS unlisted ad, 18 s (4:5)","InJ5sXiSvRk":"UPS ad: luxury and premium goods","tfk9L4F1VPc":"UPS unlisted ad, 26 s (4:5)","bV1taIQ6F-A":"UPS ad: manufacturing (third cut)","-PUjcgvgPxw":"UPS ad: industrial manufacturing (vertical, voice-over)","l6d31WpQyxc":"UPS ad: industrial manufacturing (square)","qROPAuI59Ds":"UPS unlisted ad, 17 s (square)"}
CH={'yt:UPS':'@UPS channel','yt:UPS-unlisted':'YouTube ad, unlisted','ad':'YouTube ad, unlisted','youtube:@insureshield':'InsureShield channel',None:'On ups.com'}
CATS=[('campaign','Campaigns'),('ads','Unlisted YouTube ads'),('shorts','Funny Shorts: drivers and dogs'),('stories','Customer stories and small business'),('howto','Instructions and how it works'),('b2b','B2B services and company'),('insure','InsureShield')]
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
    v0=int(float(r['views'] or 0)); d0=int(float(r['dur'] or 0)); l0=r['likes']
    if r['acc'] in ('ad','yt:UPS-unlisted'): cat='ads'
    elif r['acc']=='youtube:@insureshield': cat='insure'
    elif v0>=100000 and (l0 in (None,'') or float(l0)/v0<0.001): cat='campaign'
    elif vt in ('how-to/tutorial','product demo') or 'How It Works' in t: cat='howto'
    elif vt=='customer story' or re.search(r'small business',t,re.I): cat='stories'
    elif d0<=60 and vt in ('social cut/teaser','other','brand film/anthem','recruiting/employer brand','event/keynote recording'): cat='shorts'
    else: cat='b2b'
    if not r['dur'] and isinstance(r['meta'],dict): r['dur']=secs(r['meta'].get('duration'))
    for k in ('views','likes','dur','wpm','gpct'):
        try: r[k]=None if r[k] in (None,'','None') else (float(r[k]) if k in('wpm','gpct') else int(float(r[k])))
        except Exception: r[k]=None
    v,l=r['views'],r['likes']; lr=(l/v*100 if v and l is not None else None)
    pr=None if (v is None or cat in ('ads','insure')) else ('p' if cat=='campaign' else 'o')  # UPS rule: 100K+ views with hidden likes or a like rate below 0.1%
    hook=r['hook'] or {}; meta=r['meta'] or {}; live=r['live'] or {}; audio=r['audio'] or {}
    long_=('long' in (r['model'] or ''))
    o=dict(t=t,cat=cat,ch=CH.get(r['acc'],'YouTube'),acc=r['acc'],dur=int(r['dur'] or 0),d=mmss(r['dur']),v=v,vs=num(v),lr=None if lr is None else round(lr,3),pr=pr,vt=VT.get(vt,vt),hk=hook.get('type'),hq=(hook.get('first_5s_verbatim') or '').strip(),face=hook.get('face_in_first_3s'),kind=meta.get('kind'),lang=(meta.get('language') or '')[:2].lower(),fun=r.get('funnel'),ser=(r.get('series') if r.get('series') not in (None,'n/a') else ''),long=long_)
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
    if pr and lr is None: g.append(['Promotion','Signs of promotion (hypothesis)' if pr=='p' else 'No signs of promotion'])
    if lr is not None: g.append(['Like rate',f"{lr:.2f}%"+('' if not pr else (' · signs of promotion' if pr=='p' else ' · no signs of promotion'))])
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
    if r.get('gpct') is not None: s.append(['Graphics',f"{r['gpct']}% of runtime"])
    if meta.get('aspect_ratio'): s.append(['Frame',meta['aspect_ratio']])
    tt=[]
    if hook.get('type'): tt.append(['Hook · '+hook['type'],(hook.get('first_5s_visual') or '')[:160]])
    if r.get('nd'): tt.append(['Structure',[str(x).capitalize() for x in r['nd']][:3]])
    if r.get('tone'): tt.append(['Tone',[str(x).capitalize() for x in r['tone']][:3]])
    if r.get('promise'): tt.append(['Promise',' · '.join(str(x).capitalize() for x in r['promise'][:3])])
    if r.get('brand_first') and r['brand_first'] not in ('n/a',''): tt.append(['Reveal','Brand at '+str(r['brand_first'])])
    if r.get('wpm'): tt.append(['Voice pace',f"{r['wpm']} words/min"])
    if r.get('cta'): tt.append(['Call to action',str(r['cta']).capitalize()])
    b=[]
    for m in re.finditer(r'"t":"([^"]*)","type":"([^"]*)"',r.get('beats') or ''):
        b.append([secs(m.group(1)),BT.get(m.group(2).lower(),'x')])
    b=[x for x in b if x[0]<=max(o['dur'],1)]
    pp[id]={'f':f[:5],'t':{'g':g,'s':s,'t':tt,'an':1 if meta.get('kind')=='animation' else 0,'ai':0},'b':b if not long_ else [],'l':o['dur'],'c':'','sl':[]}
json.dump(dict(v=out,cats=CATS),open('videos.json','w'),ensure_ascii=False)
json.dump(pp,open('passport_ups.json','w'),ensure_ascii=False)
import collections
print(len(out),collections.Counter(o['cat'] for o in out.values()),collections.Counter(o['pr'] for o in out.values()))
