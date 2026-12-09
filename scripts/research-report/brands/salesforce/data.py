# Brand data for the report template (Salesforce). Content lives in content/*.md; this file holds structured blocks.
BRAND='Salesforce'
SLUG='salesforce-video-marketing-strategy'
TITLE='Salesforce Video Marketing Strategy: Ads & Data (2026)'
DESC='We analyzed 847 Salesforce YouTube videos, 210 Reels, LinkedIn and YouTube ads: the MrBeast Super Bowl ad, Dreamforce, Slack ads and what B2B marketers can copy.'
H1='Salesforce Video Marketing Strategy: Commercials, Ads and What Actually Earns Views'
LEDE='How does Salesforce use video marketing? We analyzed a full year of Salesforce video — 847 YouTube videos, 210 Instagram Reels, 150 YouTube ads and its Super Bowl commercial with MrBeast. The short answer: Salesforce gathers attention at two peaks of the year, the Super Bowl and Dreamforce, and keeps Slack advertising and training channels running all year. 90 videos bring 98% of its YouTube views. Here is what B2B marketers can copy.'
FACTS=['<b>90 of 847</b> videos drive <b>98%</b> of YouTube views','<b>65.6M</b> views on one MrBeast Short','Organic median: <b>~2,000</b> views']
BYLINE='Lava Media research · Data: Dec 3, 2025 – Dec 3, 2026 · Updated Dec 9, 2026'
PUBLISHED='2026-12-09'; MODIFIED='2026-12-09'
TOP=['examples','lessons']; TOP_AFTER=None
NOINDEX=False
PERIOD='Data: Dec 3, 2025 – Dec 3, 2026'
SERIES='B2B video research · 02 of 10'
HERO=dict(num='98%',clip1='68.46%',pp='90 promoted videos',po='757 organic videos',cap_mid='bring <strong>98% of all views</strong>. The other',cap_end='share the remaining 2%.',paid=98)
NAV=[('examples','Video examples'),('lessons','What to borrow'),('card','Brand card'),('ecosystem','Ecosystem'),('funnel','Goals and funnel'),('volume','Budget'),('numbers','Paid vs organic'),('commercials','Commercials and TV'),('sports','Sports'),('youtube-ads','YouTube ads'),('youtube','YouTube channels'),('live','Live and long'),('linkedin','LinkedIn'),('instagram','Instagram'),('other','Other platforms'),('website','Website'),('messages','Messages'),('creative','Creative'),('faq','FAQ'),('methodology','Methodology')]

PLATFORMS=[
('yt','YouTube · 5 channels','847','videos a year, 16 a week','148.1M views and 1.25M subscribers. The training channels live on organic views in the hundreds and thousands per video.',('16:9',98),'98% of views from 90 promoted videos'),
('yt','YouTube ads · US','150','ads on 30 unlisted videos','109 of 150 are Slack ads. A video lives in advertising for about a month.',('16:9',None),'The ad library shows no views'),
('ig','Instagram','210','Reels a year, 4 a week','20.3M views, median 20K. 12 Reels about Formula 1 bring 64% of views.',('9:16',None),'None promoted by our rule; Meta ads not checked'),
('li','LinkedIn','232','posts since September 15, 61 with video','6.9M followers. In advertising, 25 videos out of 142 ads.',('1:1',None),'LinkedIn does not disclose views'),
('web','Website','6 / 99','top pages carry a player','≈1.7M visits a month to the top 100 pages (Semrush estimate). Pages with a player get ≈3% of that traffic, a lower bound.',('web',None),'Lower bound: lazy players are missed'),
('tv','Super Bowl and brand','2','Super Bowls in a row: 2025 and 2026','MrBeast at Super Bowl LX in 2026; Matthew McConaughey has been the face of the brand since 2022.',('16:9',None),'TV impressions not measured'),
('sp','Sports','F1','global partner since April 2022','Plus Visa Cash App Racing Bulls and the FIFA World Cup 2026 from June 2026.',('sport',None),'Broadcast reach not measured'),
('tt','TikTok','73.1K','followers','The 16 latest videos have a median of about 850 views. Maintained, but not a main platform.',('9:16',None),'Not a main platform'),
]

STORYBOARDS=[
dict(n='01',tab='MrBeast Short',title='How MrBeast Executes Massive Ideas (The 27-Day Slack Strategy), 30 sec',meta='65.6M views, promoted',yt='lb6vdKGFz6Y',dur=30,beats=[(0,'0:00','A Slack notification from Jimmy, “I’ve got an idea…”, and a screenshot of the tweet about the Super Bowl.'),(12,'0:12','The task: a huge project in 27 days.'),(17,'0:17','The team works in Slack.'),(28,'0:28','Logos.')],principle='The product is shown through the backstage of someone else’s famous project.'),
dict(n='02',tab='Super Bowl spot',title='Salesforce Big Game Ad: @MrBeast’s Vault, 32 sec',meta='524K views, organic',yt='Lp9OEfkWfLI',dur=32,beats=[(0,'0:00','“I just put $1 million in this vault.”'),(7,'0:07','The rules: the riddles are hidden in the spot.'),(12,'0:12','Slackbot as a helper.'),(21,'0:21','Send the code in Slack, scan the QR.')],principle='The ad is a game in which the product is the player’s tool.'),
dict(n='03',tab='Formula 1',title='Formula 1 is an Agentic Enterprise ft Daniel Ricciardo, 30 sec',meta='12.5M views, promoted',yt='o6vJ5LLv4q8',dur=30,beats=[(0,'0:00','Ricciardo to camera: “I know a thing or two about data.”'),(10,'0:10','Salesforce does the same for F1.'),(13,'0:13','F1 executives on fans and data.'),(18,'0:18','A voice-over lists qualities; Ricciardo jokingly tries them on himself.'),(23,'0:23','The card “Agentic Enterprise”.')],principle='A celebrity opens the video; a real customer proves it.'),
dict(n='04',tab='Keynote in 3 minutes',title='Hey AI, Meet the #1 CRM | Dreamforce 2026 Main Keynote in 3 Minutes, 3:37',meta='2.2M views, promoted',yt='y6ol1YE4NMA',dur=217,beats=[(0,'0:00','Benioff on stage.'),(38,'0:38','The problem: AI is probabilistic, business is not.'),(74,'1:14','Dario Amodei (Anthropic) as an independent witness.'),(102,'1:42','Patrick Stokes shows agents with names.'),(184,'3:04','How to manage agents.'),(212,'3:32','“Watch the full keynote”.')],principle='A recap as a mini-drama: problem → witness → solution.'),
dict(n='05',tab='The Grout Guy',title='See How The Grout Guy Scales Service with Agentforce, 3:06',meta='243K views, promoted',yt='ghQNlEx4lxc',dur=186,beats=[(0,'0:00','“I call myself an accidental entrepreneur.”'),(16,'0:16','What the business is.'),(32,'0:32','The old system got in the way.'),(55,'0:55','Agentforce.'),(75,'1:15','The agent “Groutie” answers customers.'),(98,'1:38','The technicians’ mobile app.'),(164,'2:44','Titles: “2 minutes per order”, “+40% in a year”.')],principle='A small business with character; the numbers come at the end, as titles.'),
dict(n='06',tab='Slackbot ad',title='Slackbot ad (30 sec, US)',meta='YouTube ad, unlisted',yt='0RMi_OXA_L0',dur=30,beats=[(0,'0:00','“Most AI takes a long time to set up. Slackbot is ready at once.”'),(5,'0:05','Webflow’s CMO asks Slackbot a question about a newsletter.'),(15,'0:15','Customer quotes.'),(24,'0:24','slack.com/ai.')],principle='A real question from a real customer in the interface instead of an actor.'),
]
VIDEOS=[]; LINKS=[]

# scene cards: a photo with the section's key figures
CARDS={
 'commercials':dict(img='c1',kicker='Super Bowl LX',title='A YouTube creator next to a movie star',stats=[('65.6M','views of the MrBeast and Slack Short (promoted)'),('524K','views of the Super Bowl spot itself on the channel'),('~1,300','searches a month for “mr beast salesforce commercial” (Semrush estimate)')]),
 'sports':dict(img='c2',kicker='Formula 1 since 2022',title='Sport as a story about the product',stats=[('12.5M','views of the Ricciardo video on YouTube (promoted)'),('9.0M','views of the Fan1 contest Reel on Instagram'),('608K','likes on that Reel, 6.7% of views')]),
 'youtube-ads':dict(img='c3',kicker='Ad library',title='The constant ad is Slack',stats=[('109 of 150','US YouTube ads are about Slack'),('30 sec','median length of an ad video'),('31 days','median life of a video in advertising')]),
 'youtube':dict(img='c4',kicker='Five channels',title='A storefront and four classrooms',stats=[('1,996','organic median views on the main channel'),('3,493','organic median views on the developer channel'),('23.6','views per 1K subscribers on the developer channel; 2.3 on the main')]),
 'live':dict(img='c5',kicker='Dreamforce',title='One keynote, three lengths',stats=[('19.7M','views of the full 1 h 48 min keynote (promoted)'),('2.2M','views of the 3-minute cut (promoted)'),('646K','views of the 7-minute recap (promoted)')]),
 'linkedin':dict(img='c6',kicker='6.9M followers',title='Three posts a day, one in four is a video',stats=[('61 of 232','posts carry video'),('76 vs 118','median reactions: video posts vs the rest (hypothesis)'),('25 of 142','ads by Salesforce pages are video')]),
 'instagram':dict(img='c7',kicker='210 Reels a year',title='Reach rests on Formula 1',stats=[('64%','of views come from 12 Reels about Formula 1'),('20,478','median views of a Reel'),('1.4%','median like rate')]),
}
VOLUME=None; LESSONS=None
KF=[('98%','of YouTube views from 90 videos'),('2','peaks: February and September'),('109','of 150 US YouTube ads are Slack'),('30.2M','views on 22 promoted long recordings'),('1,634','median views of organic Shorts; long videos 2,913'),('23.6','views per 1K subscribers, developer channel'),('9.0M','views of the Fan1 contest Reel'),('0 of 8','creative attributes linked to organic views')]
FLOORS=[('Brand and event','attention of a mass audience','65.6M','views of the MrBeast and Slack Short'),('Conferences','product news, the main keynote of the year','19.7M','views of the Dreamforce 2026 keynote'),('Product advertising','subscription, trial','109 of 150','US YouTube ads are Slack'),('Customer stories','proof: it already works this way','1.5–3 min','videos about small and medium business'),('Education','adoption and retention','220–3,500','organic median views per video'),('Social','frequency of contact','210','Reels a year, median 20K'),('Website','explain the product on the page','6 of 99','top pages with an embedded player')]
FLOORS_CAP='Seven layers of Salesforce video, each with its own job. Left: an example from the data.'
FUNNEL=[('Awareness',111),('Consideration',89),('Education and adoption',34),('Retention',6),('Conversion',2)]
FUNNEL_UNIT='of 250 analyzed videos'
FUNNEL_CAP='Funnel stage of the 250 analyzed videos (Gemini tagging).'
PROMISES=[]
AFTER=['ecosystem','funnel']
LESSON_IMG=['l%02d'%k for k in range(1,8)]
EVO_FIRST='**2022'
HOOKS_FIRST='**A logo'

# ---- video picks ----
MAIN_ACC='yt:salesforce'
SPORT_BADGE='Driver of the Day'
FORMATS_NOTE='Instagram Reels, LinkedIn videos and ads, and the videos on the website are not on YouTube, so they have no player here.'
HOOKS=[(('logo/brand open','brand open','brand/logo open'),[]),('bold claim',['lb6vdKGFz6Y']),('question',['mMWWU4PambM']),('pain point',['q4DPjkDwVg0','oKejNKAM5BQ']),('problem',['JBQxy2nQTxs']),('story',['ghQNlEx4lxc']),('visual stunt',['6II_REH0O-o']),('humor',['o6vJ5LLv4q8'])]
def FORMATS(C):
    pick,VV,MAIN=C['pick'],C['VV'],C['MAIN']
    P=lambda fn,n,seed=():list(seed)+pick(lambda k,o:fn(k,o) and k not in seed,n-len(seed))
    return [('Promoted Short (up to 60 s)',P(lambda k,o:o['pr']=='p' and o['dur']<=60,4,['lb6vdKGFz6Y','o6vJ5LLv4q8'])),
            ('YouTube ads (US)',P(lambda k,o:o['acc']=='ad',4,['0RMi_OXA_L0','0MsZApO3CCA'])),
            ('Customer story',P(lambda k,o:o['vt']=='Customer story' and MAIN(k,o),4,['ghQNlEx4lxc','JBQxy2nQTxs'])),
            ('Brand film',P(lambda k,o:o['vt']=='Brand spot' and o['acc']!='ad',4)),
            ('Lesson (how-to)',P(lambda k,o:o['vt']=='Tutorial' and not o['long'],4)),
            ('Product demo',P(lambda k,o:o['vt']=='Product demo' and not o['long'],4)),
            ('Explainer',P(lambda k,o:o['vt']=='Explainer',4,['mMWWU4PambM'])),
            ('Cut, teaser',P(lambda k,o:o['vt']=='Teaser',4))]
def ORGANIC_ROWS(C): return []
def WSEL(C):
    pick,VV,MAIN,re=C['pick'],C['VV'],C['MAIN'],C['re']
    acc=lambda a,n=1:pick(lambda k,o:o['acc']==a and o['pr']=='o' and not o['long'],n)
    return {
     'ecosystem':lambda:['lb6vdKGFz6Y','wYFt9NCYaVI','ghQNlEx4lxc','a3sD9YUsk9c'],
     'funnel':lambda:pick(lambda k,o:o['fun']=='awareness' and MAIN(k,o),1)+pick(lambda k,o:o['fun']=='consideration' and MAIN(k,o),1)+pick(lambda k,o:o['acc']=='ad',1)+pick(lambda k,o:o['acc']=='yt:SalesforceSupport' and o['pr']=='p',1),
     'volume':lambda:pick(lambda k,o:o['acc']=='ad',2)+pick(lambda k,o:o['acc']=='yt:SalesforceSupport' and o['pr']=='p',2),
     'numbers':lambda:pick(lambda k,o:o['pr']=='p',4),
     'commercials':lambda:['Lp9OEfkWfLI','lb6vdKGFz6Y','6II_REH0O-o','OBQELGS13XA'],
     'sports':lambda:['o6vJ5LLv4q8','5wuY_qBUEs8'],
     'youtube-ads':lambda:pick(lambda k,o:o['acc']=='ad',4),
     'youtube':lambda:acc('yt:SalesforceDevs')+acc('yt:SalesforceArchitects')+acc('yt:SalesforceAdmins')+acc('yt:SalesforceSupport'),
     'live':lambda:['wYFt9NCYaVI','SCbNRvimkRA','y6ol1YE4NMA']+pick(lambda k,o:'This Month' in o['t'],1),
     'website':lambda:pick(lambda k,o:o['acc'] is None,4),
     'messages':lambda:pick(lambda k,o:o['vt']=='Customer story' and MAIN(k,o),2)+pick(lambda k,o:o['vt']=='Keynote or session' and not o['long'],2)}

# the brand's commercials gallery page (gallery.py): url, hero chip label[, intro sentence]
COMMERCIALS=('/commercials/salesforce/','All 36 Salesforce commercials')
