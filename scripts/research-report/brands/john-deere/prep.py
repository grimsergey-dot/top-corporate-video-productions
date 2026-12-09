# Builds videos.json (page data) and passport entries from the research DB export (john-deere_videos.json).
import json,re
rows=json.load(open('john-deere_videos.json'))
# embedding is disabled for these ad uploads (oEmbed 401), so the popup cannot play them
DROP={'WpC8vFYbDXs','-vtZ2f9YkzU','MV-vA788S3U','FqmhXgIeluo','1YFP_MqUInY','0mjVWyt0Gww','Nu1jFGETYaE','gklK89RTKGc'}
rows=[r for r in rows if r['vid'][3:] not in DROP]
# two unlisted Deere spots that Gemini did not analyze (section 19); length and views are from the report
for vid,t in (('pP9MIa6ha9A','Take Me Out to the Ball Game | John Deere'),('_QjMlKoxiQ0','Get Ready for Fall | John Deere')):
    rows.append(dict(vid='yt:'+vid,acc='ad',title=t,dur=30,views=None,likes=None,vt='brand film/anthem',model='',meta={},hook={},live={},audio={},beats=''))
# YouTube titles and channels of the ad videos (oEmbed, Dec 9, 2026); internal file names replaced with readable labels
T={"cfC27F1T-Ow":"John Deere Operations Center™","3EKy7Z5PGO0":"Trailer Loading a John Deere Compact Track Loader","4H3Sw8C7SJg":"Meade Hometown Support","7-1C6JnSohs":"Shoppa's: A Country Legacy","7zFhlG0o_nc":"NEW John Deere 331P: What You Should Know","9IgM3hOji7k":"Tough Job? Get A Tough Tractor From Hutson Inc.","9ahDNSYGLVI":"JESCO ad: compact equipment","CWI9LBoD8TA":"This is my John Deere: Scott Landrey","C_kLjgRIeOQ":"Welcome to Shoppa's in Beaumont","GeTPUnCQAEo":"Not Equal | John Deere Excavators","HO5QFX-F0cM":"John Deere 5E Utility Tractor with 0% for 72 - Sloan Implement","J6MbQ9N02sg":"Sloan's First: Pistorius Farms","MZRMC2_yrnc":"McCoy Rents. Rental Equipment To Keep Your Jobs Moving!","NI_XXVPMVm8":"John Deere Compact Utility Tractor Lineup","OXASdVc0d04":"2026 Summer Power Up Sale","XmPCmHRgioU":"2026 Fall Power Up Sale","_xNQAxbyygo":"Revels Turf & Tractor ad: compact utility tractors","c9dSXBrgfx0":"This is my John Deere: Randy Bump Farms","dcz3ZTa9y5Y":"Sloan's First: Third Day Farms","eqkLDuIvhes":"Sloan Implement ad: 4075R tractor","f7h_vYtp0WA":"Shop Gators at Sloan Implement","jp-xziC8Bz0":"Sloan Implement - Parts, Sales, & Service","kyCzhquQ_n4":"May 3025E Sale at Meade Tractor","sVUIuT-fPDk":"Shoppa's + John Deere: The Team You Pick Matters","vgxLIB9TR1U":"Get 0% Financing on 1-4 Series Compact Tractors at AGUP","w2ssH76uYwA":"America 250 Extended Offer for 1-4 Series Tractors","3X1X-y9FqLQ":"Hutson ad: compact construction equipment","AyZPrjN4b-g":"Enjoy Extra Savings","BmoOni4nW_k":"Ag-Pro is Powering Productivity This Spring!","Av8c6AlCQk0":"Hutson ad: commercial mowers (square)","Ka69ivZb4lE":"Still Running: More Parts at More Price Points | John Deere","Poq4xaEtYvs":"John Deere Equipment","UBWkLOhqSSY":"Dealer ad: commercial mowers (square)","XCDFkbczh7I":"Book EOY Service Inspections","_Fd5egMtpqM":"Compact Utility Tractors","aXzVUh2Rxzk":"John Deere Gator XUV - Valley Plains Equipment","rB3hYtLoUGk":"Easy To Get Started.","uwIqI1q9r3o":"Mt. Gravelmore - 1 Series Tractors | John Deere","zOyZnkTFlIQ":"Expert Equipment Care","-MNRS-wS1H0":"Built for Any Kind of Work Day | John Deere"}
AU={"4H3Sw8C7SJg":"Meade Tractor","7-1C6JnSohs":"Shoppa's John Deere","7zFhlG0o_nc":"Brooks Tractor","9IgM3hOji7k":"Hutson","9ahDNSYGLVI":"JESCO","CWI9LBoD8TA":"Sloan Implement","C_kLjgRIeOQ":"Shoppa's John Deere","HO5QFX-F0cM":"Sloan Implement","J6MbQ9N02sg":"Sloan Implement","MZRMC2_yrnc":"McCoy Construction & Forestry","NI_XXVPMVm8":"Western Equipment","OXASdVc0d04":"Ag-Pro","XmPCmHRgioU":"Ag-Pro","_xNQAxbyygo":"Revels Turf & Tractor","c9dSXBrgfx0":"Sloan Implement","dcz3ZTa9y5Y":"Sloan Implement","eqkLDuIvhes":"Sloan Implement","f7h_vYtp0WA":"Sloan Implement","jp-xziC8Bz0":"Sloan Implement","kyCzhquQ_n4":"Meade Tractor","sVUIuT-fPDk":"Shoppa's John Deere","vgxLIB9TR1U":"AGUP","w2ssH76uYwA":"Meade Tractor","3X1X-y9FqLQ":"Hutson","AyZPrjN4b-g":"ad upload channel","BmoOni4nW_k":"Ag-Pro","Av8c6AlCQk0":"Hutson","Poq4xaEtYvs":"ad upload channel","UBWkLOhqSSY":"ad upload channel","XCDFkbczh7I":"ad upload channel","_Fd5egMtpqM":"ad upload channel","aXzVUh2Rxzk":"Valley Plains Equipment","rB3hYtLoUGk":"ad upload channel","zOyZnkTFlIQ":"ad upload channel"}
# ad views are not in the export; the report gives them for these spots (video pages, Dec 9, 2026)
VS={'pP9MIa6ha9A':'23.38M','_QjMlKoxiQ0':'785K','-MNRS-wS1H0':'315K','Ka69ivZb4lE':'171K','BmoOni4nW_k':'817K','GeTPUnCQAEo':'21K','uwIqI1q9r3o':'10.8K'}
CH={'yt:JohnDeere':'@JohnDeere channel',None:'On deere.com'}
CATS=[('collab','Creators and MLB'),('shorts','Shorts and social sketches'),('product','Product, demos, instructions'),('stories','Customers and farming stories'),('spots','Deere ad spots'),('dealers','Dealer advertising'),('site','On deere.com')]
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
    id=r['vid'][3:]; t=(r['title'] or T.get(id) or '').strip(); t=re.sub(r'\s*\|\s*John Deere\s*$','',t)
    vt=r.get('vt') or ''; ser=' '.join(str(r.get(k) or '') for k in ('series','fmt'))+' '+t
    d0=int(float(r['dur'] or 0)) or secs((r['meta'] or {}).get('duration'))
    if r['acc'] is None: cat='site'
    elif r['acc']=='ad': cat='spots' if id not in AU else 'dealers'
    elif '@' in t: cat='collab'
    elif vt=='customer story' or vt=='brand film/anthem' and d0>120: cat='stories'
    elif d0<=60 or vt=='social cut/teaser': cat='shorts'
    else: cat='product'
    if not r['dur'] and isinstance(r['meta'],dict): r['dur']=secs(r['meta'].get('duration'))
    for k in ('views','likes','dur','wpm','gpct'):
        try: r[k]=None if r[k] in (None,'','None') else (float(r[k]) if k in('wpm','gpct') else int(float(r[k])))
        except Exception: r[k]=None
    v,l=r['views'],r['likes']; lr=(l/v*100 if v and l is not None else None)
    pr=None if (v is None or lr is None) else ('p' if v>=10000 and lr<0.1 else 'o')  # our rule: 10K+ views and a like rate below 0.1%
    hook=r['hook'] or {}; meta=r['meta'] or {}; live=r['live'] or {}; audio=r['audio'] or {}
    long_=('long' in (r['model'] or ''))
    o=dict(t=t,cat=cat,ch=(CH.get(r['acc'],'YouTube') if r['acc']!='ad' else ('YouTube ad · '+AU[id] if id in AU else 'YouTube ad · John Deere')),acc=r['acc'],dur=int(r['dur'] or 0),d=mmss(r['dur']),v=v,vs=num(v) or VS.get(id,''),lr=None if lr is None else round(lr,3),pr=pr,vt=VT.get(vt,vt),hk=hook.get('type'),hq=(hook.get('first_5s_verbatim') or '').strip(),face=hook.get('face_in_first_3s'),kind=meta.get('kind'),lang=(meta.get('language') or '')[:2].lower(),fun=r.get('funnel'),ser=(r.get('series') if r.get('series') not in (None,'n/a') else ''),long=long_)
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
    elif id in VS: g.append(['Views',f"about {VS[id]} (video page, Dec 9, 2026; includes ad impressions)"])
    if lr is not None: g.append(['Like rate',f"{lr:.2f}%"+('' if not pr else (' · promoted by our rule' if pr=='p' else ' · organic by our rule'))])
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
json.dump(pp,open('passport_john-deere.json','w'),ensure_ascii=False)
import collections
print(len(out),collections.Counter(o['cat'] for o in out.values()),collections.Counter(o['pr'] for o in out.values()))
