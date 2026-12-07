# Builds videos.json (page data) and passport entries from the research DB export (aws_videos.json).
import json,re
rows=json.load(open('aws_videos.json'))
T={"w-_u7E4ySAg":"Success stories of AWS Certified professionals","EJQkBd_-CMo":"AWS Summit Series 2017 – New York: Rafael Soltanovich","e2xLV7pCOLI":"What is DNS? Introduction to Domain Name System","tCEzxbuOjLs":"Getting Started with Caching: Turbocharging Your Application Workloads","ecv-19sYL3w":"Introduction to Amazon S3","mhItmKsB5tQ":"Amazon Bedrock: Fast-track gen AI from prototype to production","Ds7z4JA5gB4":"Epsilon Transforms Marketing Campaigns with Amazon Bedrock AgentCore","-SZHt2t-LnI":"AWS re:Invent 2019: Build high-volume email applications with Amazon SES","4pHhz6YL45I":"Getting Started on Amazon SES","a9__D53WsUs":"What is AWS?","d2taA_UgoHI":"Building a resilient career through AWS re/Start and AWS Certification","qHvYOKbTkVY":"Cloud Engineer Pivots His Career with AWS re/Start and AWS Certification","YDqTaZ4dpXc":"Amazon Bedrock AgentCore: Accelerate your AI Agents into Production","YuHQAcNzAsE":"Capital One improves cloud resilience with help from AWS","4FcUtjfkgB8":"McDonald’s CTO Tom Gergets Discusses the Company’s Cloud-Enabled Digital Transformation","t48aVpw6kkI":"What is Amazon EC2?","nUI7G9UzyN8":"What is AWS WAF (Web application firewall)?","c77Kz3eBH7M":"AI-powered cloud data warehousing with Amazon Redshift","k6H4axO_LJY":"reInvent Analytics with Amazon Redshift","eby75koNf0c":"AWS Data Insights Day: Customer Spotlight on McDonald’s","etSqI7XkJ28":"What is Amazon Relational Database Service","TCnmtSY2dFM":"AWS re:Invent 2020: How Disney+ scales globally on Amazon DynamoDB","SXSqhTn2DuE":"AWS Identity and Access Management (IAM)"}
CH={'yt:amazonwebservices':'Main channel','yt:awsdevelopers':'Developer channel','yt:awseventschannel':'Events channel','yt:awspartnernetwork':'Partner channel','yt:3rdparty':'Third-party upload','ad':'YouTube ad, unlisted',None:'On aws.amazon.com'}
CATS=[('ads','Brand and product ads'),('series','Series and shows'),('stories','Customer stories'),('explainers','Explainers and demos'),('howto','Tutorials and how-to'),('keynotes','Keynotes and sessions'),('talks','Talks and interviews'),('other','Other')]
SER=re.compile(r"cloud report|generaily|in the field|gameday|think quick|safe room|what.s next|rapid replay",re.I)
def mmss(s):
    s=int(s or 0); return (f'{s//3600}:{s%3600//60:02d}:{s%60:02d}' if s>=3600 else f'{s//60}:{s%60:02d}')
def num(n):
    if n is None: return ''
    return f'{n/1e6:.2f}'.rstrip('0').rstrip('.')+'M' if n>=1e6 else (f'{n/1e3:.0f}K' if n>=10000 else f'{n:,}')
def secs(t):
    p=[int(x) for x in re.findall(r'\d+',str(t))][-3:]
    return sum(v*60**k for k,v in enumerate(reversed(p))) if p else 0
VT={'how-to/tutorial':'Tutorial','customer story':'Customer story','explainer':'Explainer','event/keynote recording':'Keynote or session','webinar/livestream':'Webinar or live show','product demo':'Product demo','thought leadership/interview':'Interview','brand film/anthem':'Brand spot','social cut/teaser':'Teaser','recruiting/employer brand':'Employer brand'}
BT={'hook':'h','problem':'p','pain point':'p','solution':'s','features':'f','benefits':'b','brand story':'B','how it works':'w','customer story':'u','instructions':'i','proof':'r','story':'t','summary':'m','event recap':'e','humor':'j','product':'d','product demo':'d','demo':'d','call to action':'c','cta':'c'}
out={}; pp={}
for r in rows:
    id=r['vid'][3:]; t=(r['title'] or T.get(id) or '').strip(); t=re.sub(r'\s*\|\s*Amazon Web Services\s*$','',t)
    vt=r['vt'] or ''; ser=' '.join(str(r.get(k) or '') for k in ('series','fmt'))+' '+t
    if r['acc']=='ad' or r['sr']=='campaign' or vt=='brand film/anthem': cat='ads'
    elif SER.search(ser): cat='series'
    elif vt=='customer story': cat='stories'
    elif vt in ('explainer','product demo'): cat='explainers'
    elif vt=='how-to/tutorial': cat='howto'
    elif vt=='event/keynote recording': cat='keynotes'
    elif vt in ('webinar/livestream','thought leadership/interview'): cat='talks'
    else: cat='other'
    v,l=r['views'],r['likes']; lr=(l/v*100 if v and l is not None else None)
    pr=None if v is None else ('p' if v>=10000 and lr is not None and lr<0.1 else 'o')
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
json.dump(pp,open('passport_aws.json','w'),ensure_ascii=False)
import collections
print(len(out),collections.Counter(o['cat'] for o in out.values()),collections.Counter(o['pr'] for o in out.values()))
print(collections.Counter(o['fun'] for o in out.values()))
for k,o in out.items():
    if re.search(r'medicines|score tells|hunting for answers|frustrating wait|Ziyang|strawberry|pack for re:Invent|buckets',o['hq'],re.I): print('HOOKQ',k,o['hk'],o['hq'][:80])
print([ (k,o['t'][:40],o['vs']) for k,o in out.items() if o['cat']=='series'])
print([ (k,o['t'][:50]) for k,o in out.items() if re.search(r'F1|Formula|NFL|NBA|Bundesliga|PGA|Next Gen|sport|golf',o['t'],re.I)])
print([ (k,o['t'][:50],o['vs']) for k,o in out.items() if re.match(r'(Introducing|Meet|Announcing)',o['t'])])
