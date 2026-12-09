# Builds videos.json (page data) and passport entries from the research DB export (aws_videos.json).
import json,re
rows=json.load(open('salesforce_videos.json'))
DROP={'iIv6ggetjxE','2nqZpzapWck','zTTzVT-2Mug'}  # not embeddable (oEmbed 401)
rows=[r for r in rows if r['vid'][3:] not in DROP]
T={"NyFzxa3BCK0":"How to Build an Email Marketing Strategy + How Marketing Cloud Can Help | Salesforce Explained","hqdJwbUdf0Y":"Slackbot isn't just AI. It's a teammate.","SmTXLC2Gco8":"Slack x Wolf & Badger | No More Nudging","j9lMwBlw6kg":"Slackbot ends prep panic.","K54wVhf9gXY":"Bring your files into the conversation with Google Drive in Slack.","c6pKPcuLQms":"Slackbot is here.","f_KJ4tSq6p8":"Slackbot isn't just AI. It's a teammate.","p4CRZL7MPys":"Slack helps the National Weather Service turn forecasts into action","T_fgjv7saTA":"Bring Agentforce AI into the work","fmXSY0XjpcM":"Build Targeted Advertising In 3 Steps - Data Cloud Double Click","3h9bK4HpoGM":"Easy for scaling | Slack is the easiest decision in business","R4Ce-wMqHHY":"Slack x Wolf & Badger | Safety First","OBQELGS13XA":"Watch My Super Bowl Ad To Win $1,000,000!","o8NBN4L9xyk":"How to Find More Leads & Win More Deals with Salesforce Starter Suite","NUGXt2R_aUs":"Magicians at Work | @rpn and @Slackhq","0RMi_OXA_L0":"Slackbot: AI Made Easy","0MsZApO3CCA":"Slack x Wolf & Badger | Faster Fashion","Awr_yNFt8Bk":"Anthropic brings humanity to business interactions with Slack","GQCg3XuxqxM":"Magicians at Work 30s | @rpn and @Slackhq","IMsjMHcRwXw":"Slack helps the NWS put a forecaster in every pocket","Nxc1kQKYVdU":"When seconds count, the NWS counts on Slack","T6xQOGsoRRE":"From the control room to the frontline, the NWS relies on Slack","i7axT79ZGnQ":"Slackbot isn't just AI. It's a teammate.","lMe2Lqe9xyU":"Bring your files into the conversation with Google Drive in Slack.","mTlCdwvLCOg":"Slack | \"Doors\" 60s","wDTbX4_Dxh0":"Anthropic uses Slack Connect to stay in sync"}
CH={'yt:salesforce':'Main channel','yt:SalesforceDevs':'Developer channel','yt:SalesforceAdmins':'Admins channel','yt:SalesforceSupport':'Support channel','yt:SalesforceArchitects':'Architects channel','ad':'YouTube ad, unlisted',None:'On salesforce.com'}
CATS=[('campaign','MrBeast and Super Bowl'),('ads','Slack and brand ads'),('events','Dreamforce and keynotes'),('stories','Customer stories'),('explainers','Explainers and demos'),('howto','Lessons and how-to'),('talks','Talks and shows'),('other','Teasers and other')]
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
    id=r['vid'][3:]; t=(r['title'] or T.get(id) or '').strip(); t=re.sub(r'\s*\|\s*Salesforce\s*$','',t)
    vt=r['vt'] or ''; ser=' '.join(str(r.get(k) or '') for k in ('series','fmt'))+' '+t
    if id=='OBQELGS13XA': r['acc']='mrbeast'
    if re.search(r'mrbeast|mr ?beast|big game|super bowl|inside the beast',ser,re.I): cat='campaign'
    elif r['acc']=='ad' or vt=='brand film/anthem': cat='ads'
    elif vt=='event/keynote recording' or re.search(r'dreamforce|keynote|tdx|trailblazerdx',ser,re.I): cat='events'
    elif vt=='customer story': cat='stories'
    elif vt in ('explainer','product demo'): cat='explainers'
    elif vt=='how-to/tutorial': cat='howto'
    elif vt in ('webinar/livestream','thought leadership/interview','podcast video','news/announcement'): cat='talks'
    else: cat='other'
    if not r['dur'] and isinstance(r['meta'],dict): r['dur']=secs(r['meta'].get('duration'))
    for k in ('views','likes','dur','wpm','gpct'):
        try: r[k]=None if r[k] in (None,'','None') else (float(r[k]) if k in('wpm','gpct') else int(float(r[k])))
        except Exception: r[k]=None
    v,l=r['views'],r['likes']; lr=(l/v*100 if v and l is not None else None)
    pr=None if v is None else ('p' if v>=10000 and lr is not None and lr<0.1 else 'o')
    hook=r['hook'] or {}; meta=r['meta'] or {}; live=r['live'] or {}; audio=r['audio'] or {}
    long_=('long' in (r['model'] or ''))
    o=dict(t=t,cat=cat,ch=CH.get(r['acc'],'MrBeast’s channel' if r['acc']=='mrbeast' else 'YouTube'),acc=r['acc'],dur=int(r['dur'] or 0),d=mmss(r['dur']),v=v,vs=num(v),lr=None if lr is None else round(lr,3),pr=pr,vt=VT.get(vt,vt),hk=hook.get('type'),hq=(hook.get('first_5s_verbatim') or '').strip(),face=hook.get('face_in_first_3s'),kind=meta.get('kind'),lang=(meta.get('language') or '')[:2].lower(),fun=r.get('funnel'),ser=(r.get('series') if r.get('series') not in (None,'n/a') else ''),long=long_)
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
    if lr is not None: g.append(['Like rate',f"{lr:.2f}%"+(' · promoted by our rule' if pr=='p' else ' · organic by our rule')])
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
json.dump(pp,open('passport_salesforce.json','w'),ensure_ascii=False)
import collections
print(len(out),collections.Counter(o['cat'] for o in out.values()),collections.Counter(o['pr'] for o in out.values()))
