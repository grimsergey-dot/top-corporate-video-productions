# Brand data for the report template (UPS). Content lives in content/*.md; this file holds structured blocks.
BRAND='UPS'
SLUG='ups-video-marketing-strategy'
TITLE='UPS Video Marketing Strategy: Commercials & Data (2026)'
DESC='We analyzed 127 UPS YouTube videos, 76 Reels, LinkedIn and 30 unlisted YouTube ads: the Smart Network commercial, Title Run with Fanatics and what B2B marketers can copy.'
H1='UPS Video Marketing Strategy: Commercials, Ads and What Actually Earns Views'
LEDE='How does UPS use video marketing? We analyzed a full year of UPS video — 127 YouTube videos, 76 Instagram Reels, LinkedIn posts and 30 YouTube ads. The short answer: UPS keeps its advertising unlisted, takes reach from campaigns and from sports partners such as Fanatics and Liverpool FC, and its best organic videos are short, funny and vertical. 10 campaign videos bring 96% of its YouTube views. Here is what B2B marketers can copy.'
FACTS=['<b>10 of 127</b> videos drive <b>96%</b> of YouTube views','Shorts earn <b>3.5×</b> more than long videos','<b>88%</b> of Reels views come from partners']
BYLINE='Lava Media research · Data: Dec 3, 2025 – Dec 3, 2026 · Updated Dec 9, 2026'
PUBLISHED='2026-12-09'; MODIFIED='2026-12-09'
TOP=['examples','lessons']; TOP_AFTER=None
NOINDEX=False
PERIOD='Data: Dec 3, 2025 – Dec 3, 2026'
SERIES='B2B video research · 05 of 10'
PR_LABELS=('signs of promotion','no signs of promotion')
HERO=dict(num='96%',clip1='68.1%',pp='10 campaign videos',po='117 organic videos',cap_mid='bring <strong>96% of all views</strong>. The other',cap_end='share the remaining 4%.',paid=96,aria='96 percent of views from ten campaign videos with signs of promotion, 4 percent organic')
NAV=[('examples','Video examples'),('lessons','What to borrow'),('card','Brand card'),('ecosystem','Ecosystem'),('funnel','Goals and funnel'),('volume','Budget'),('numbers','Paid vs organic'),('commercials','Commercials and TV'),('sports','Sports'),('youtube-ads','YouTube ads'),('youtube','YouTube channels'),('live','Live and long'),('linkedin','LinkedIn'),('instagram','Instagram'),('other','Other platforms'),('website','Website'),('messages','Messages'),('creative','Creative'),('faq','FAQ'),('methodology','Methodology')]

PLATFORMS=[
('yt','YouTube @UPS','127','public videos a year, 69 of them Shorts','39.4M views; organic — 1.7M. The organic median is 1,393 views.',('16:9',96),'96% of views from 10 campaign videos'),
('yt','YouTube advertising','30','video ads, all unlisted','6.2M views for the 22 videos with an open page. 16 of 22 are no longer than 18 seconds.',('16:9',None),'Not part of the channel’s views'),
('ig','Instagram','76','Reels a year','34.4M views. Joint publications with partners are 88% of views.',('9:16',None),'Rule not checked on Instagram; Meta ads not collected'),
('li','LinkedIn','22','video posts; about 215 ads over 30 days','Median 290 reactions. Video is about 13% of advertising, mostly InsureShield.',('1:1',None),'LinkedIn does not disclose views'),
('web','Website','2 / 99','top pages link to a video','About 15.5M visits a month (Semrush estimate). 69% of traffic is tracking and login; there is no player.',('web',None),'Lower bound: lazy players are missed'),
('tv','TV and brand','2','lines in 2026','“Network of the Future” by The Martin Agency and sports stories with drivers.',('16:9',None),'TV impressions not measured'),
('sp','Sports','87%','of Reels views come from 18 sports Reels','“Title Run” with Fanatics, Liverpool FC, Dallas Cowboys.',('sport',None),'Broadcast reach not measured'),
('yt','InsureShield (YouTube)','4','videos a year','354 views. A reference archive.',('16:9',None),'A reference archive'),
]

STORYBOARDS=[
dict(n='01',tab='Smart Network',title='UPS Smart Network, 11 s',meta='Campaign · 21.8M views on the page on December 9',yt='AEY5W9pq2d8',dur=11,beats=[(0,'0:00','A label on a box turns into a glowing digital image; the voice-over says UPS has moved “from scanning to sensing”.'),(6,'0:06','A notification on screen: “RFID Confirmed Pickup”.'),(9,'0:09','Titles.')],principle='The technology is shown through a notification the customer already knows.'),
dict(n='02',tab='Title Run',title='They Didn’t Expect THIS | UPS x Fanatics Surprise Michigan Fans, 30 s',meta='@UPS · 4.3M views',yt='KnvUbMGsySM',dur=30,beats=[(0,'0:00','Two people with boxes enter a room with a line about a special package.'),(5,'0:05','The fans’ delight.'),(13,'0:13','The unboxing.')],principle='A real reaction instead of a script; the brand is in the driver’s uniform.'),
dict(n='03',tab='Best pawtners',title='We also act like this when we see our best pawtners, 24 s',meta='@UPS · 1.3M views, no signs of promotion',yt='3JQfxIh6NTg',dur=24,beats=[(0,'0:00','A caption about the chaos when our UPS driver arrives; dogs run to the door.')],principle='Someone else’s funny video about a driver is the best advertising for the service.'),
dict(n='04',tab='Pierre’s Costumes',title='Every Moment Counts: How Pierre’s Costumes Stays Ready With UPS Support, 31 s',meta='@UPS · 0.42M views',yt='4w_VnSIuJgk',dur=31,beats=[(0,'0:00','The sign of a costume shop and the owners with titles.'),(6,'0:06','Why they trust UPS.'),(22,'0:22','A link to the theater rule “the show must go on”; the phone number 1-800-PICK-UPS.')],principle='A customer story in 30 seconds.'),
dict(n='05',tab='Small business',title='5 Things I Wish I Knew Before Growing My Small Business, 8:17',meta='@UPS · 166 views',yt='HmlLO_rA1qI',dur=497,beats=[(0,'0:00','A host in an office shares five lessons; each one carries a UPS tool (batch shipping, tracking).')],principle='A creator’s advice as packaging for the product; on the UPS channel the format has not yet gathered an audience.'),
]
VIDEOS=[]; LINKS=[]

CARDS={
 'commercials':dict(img='c1',kicker='Network of the Future',title='Campaigns live as short videos',stats=[('21.8M','views of the 11-second “UPS Smart Network”'),('6.6M','views of “RFID in Logistics”'),('~210','searches a month for “ups commercial” (Semrush estimate)')]),
 'sports':dict(img='c2',kicker='Title Run with Fanatics',title='Delivery for fans, not ads at the stadium',stats=[('87%','of Instagram views come from 18 sports Reels'),('18.3M','views of 5 Reels with Fanatics'),('11.4M','views of 8 Reels with Liverpool FC')]),
 'youtube-ads':dict(img='c3',kicker='Google ad library',title='Advertising a viewer will not find on the channel',stats=[('30','video ads on YouTube since September 2023'),('22 of 22','opened ad videos are unlisted'),('11–18 s','length of 16 of the 22 videos')]),
 'youtube':dict(img='c4',kicker='One live channel',title='Funny Shorts about drivers and dogs',stats=[('64.3K','subscribers of @UPS'),('1,393','organic median views'),('22','organic views per 1K subscribers')]),
 'live':dict(img='c5',kicker='Webinars',title='Trade and supply chains for 40–61 minutes',stats=[('10','webinars over the year'),('960','median views of a webinar'),('2.8K','views of the most watched one')]),
 'linkedin':dict(img='c6',kicker='Company and people',title='A quarter of posts carry video',stats=[('22','video posts since June 19'),('290','median reactions per video post'),('~13%','of about 215 ads over 30 days are video')]),
 'instagram':dict(img='c7',kicker='76 Reels a year',title='Reach comes from partners',stats=[('34.4M','views over the year'),('88%','of views come from 22 joint Reels'),('2.3%','median like rate')]),
}
VOLUME=None; LESSONS=None
KF=[('96%','of @UPS views from 10 campaign videos'),('3.5×','Shorts earn more than long videos'),('δ 0.72','humor and a higher place in the channel'),('22 of 22','opened YouTube ad videos are unlisted'),('88%','of Reels views from 22 joint Reels'),('~500','subscribers in the month with 31.2M views'),('3 of 130','analyzed videos mention AI'),('69%','of top-page traffic is tracking and login')]
FLOORS=[('Brand and technology','show a “smart” network and trust','21.8M','views of “UPS Smart Network”'),('Sports and fans','a UPS driver brings fans the championship gear','12.2M','views of the Michigan episode on Instagram'),('Small business','help owners set up shipping','140–360','views per video of the series'),('Customer education','explain services and tools','8.3K','views of the top instruction'),('Company and people','drivers, hubs, anniversaries','1,094','reactions to the Philippines hub post'),('B2B sales','healthcare, cargo insurance','168','LinkedIn ads over 30 days: Healthcare 80, InsureShield 88')]
FLOORS_CAP='Six layers of UPS video, each with its own job. Left: an example from the data.'
FUNNEL=[('Awareness',96),('Customer education',15),('Consideration',12),('Internal comms, hiring, retention',7)]
FUNNEL_UNIT='of 130 analyzed videos'
FUNNEL_CAP='Funnel stage of the 130 analyzed videos (Gemini tagging, a benchmark).'
PROMISES=[]
AFTER=['ecosystem','funnel']
LESSON_IMG=['l%02d'%k for k in range(1,8)]
EVO_FIRST='**2002'
HOOKS_FIRST='**Humor'

# ---- video picks ----
MAIN_ACC='yt:UPS'
SPORT_BADGE='Title Run'
FORMATS_NOTE='Instagram Reels and LinkedIn videos are not on YouTube, so they have no player here.'
HOOKS=[('humor',['OrkSijEDaz8','3JQfxIh6NTg']),(('logo/brand open','brand open','brand/logo open'),['5MXZWHwWL3Y']),('story',['KnvUbMGsySM']),('bold claim',['yyN8Wn6wk6E']),('visual stunt',[]),('pain point',['mjkfUamA86k'])]
def FORMATS(C):
    pick,VV=C['pick'],C['VV']
    P=lambda fn,n,seed=():list(seed)+pick(lambda k,o:fn(k,o) and k not in seed,n-len(seed))
    c=lambda *cs:(lambda k,o:o['cat'] in cs)
    return [('@UPS: campaigns with reach of 100K+',P(c('campaign'),4,['AEY5W9pq2d8','KnvUbMGsySM'])),
            ('@UPS: vertical social videos',P(c('shorts'),4,['3JQfxIh6NTg'])),
            ('@UPS: stories, interviews, brand',P(c('stories','b2b'),4)),
            ('@UPS: instructions and demos',P(lambda k,o:o['cat']=='howto' and o['acc']=='yt:UPS',4,['uQ8WZ085ajY'])),
            ('Unlisted YouTube advertising',P(c('ads'),4)),
            ('InsureShield',P(c('insure'),4))]
def ORGANIC_ROWS(C): return []
def WSEL(C):
    pick,VV=C['pick'],C['VV']
    cat=lambda c,n=1:pick(lambda k,o:o['cat']==c,n)
    return {
     'ecosystem':lambda:['AEY5W9pq2d8','KnvUbMGsySM','HmlLO_rA1qI','eZkRq_XY4FU'],
     'funnel':lambda:['yyN8Wn6wk6E','OrkSijEDaz8','4w_VnSIuJgk','uQ8WZ085ajY'],
     'numbers':lambda:['AEY5W9pq2d8','5MXZWHwWL3Y','3JQfxIh6NTg']+cat('shorts',1),
     'commercials':lambda:['AEY5W9pq2d8','5MXZWHwWL3Y','yyN8Wn6wk6E'],
     'sports':lambda:['KnvUbMGsySM','OrkSijEDaz8','6vgwu_6v3kc','WHQf_S_WcW8'],
     'youtube-ads':lambda:cat('ads',4),
     'youtube':lambda:cat('shorts',2)+['eZkRq_XY4FU']+cat('insure',1),
     'live':lambda:['w4A_ECfr_t8'],
     'website':lambda:['Cvb1acjYVbs','qPwxBhmDtn8','eZkRq_XY4FU'],
     'messages':lambda:['yyN8Wn6wk6E','n8t22OqcXzM','HX3cokudpz0','7ko8va9gfnM']}

# the brand's commercials gallery page (gallery.py): url, hero chip label[, intro sentence]
COMMERCIALS=('/commercials/ups/','All 29 UPS commercials')
