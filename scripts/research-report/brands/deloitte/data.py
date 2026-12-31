# Brand data for the report template (Deloitte). Content lives in content/*.md; this file holds structured blocks.
BRAND='Deloitte'
SLUG='deloitte-video-marketing-strategy'
TITLE='Deloitte Video Marketing Strategy: Ads & Data (2026)'
DESC='Deloitte video marketing: paid podcast episodes, unlisted YouTube ads, McLaren and Olympics sponsorships. A year of data and what B2B marketers can copy.'
H1='Deloitte Video Marketing Strategy: Paid Reach, Podcast Ads and Sponsorships'
LEDE='How does Deloitte use video marketing? We analyzed a year of Deloitte video — 829 YouTube videos on four channels, 11 unlisted YouTube ads, 54 Instagram Reels and LinkedIn. The short answer: Deloitte buys reach for specific offers and keeps the brand alive through the Olympics, McLaren and the WNBA. Here is what B2B marketers can copy.'
FACTS=['<b>38 of 829</b> YouTube videos give <b>98%</b> of views','<b>32 of 33</b> podcast episodes ran as ads','≈<b>9.1M</b> views on <b>11 unlisted</b> ads']
BYLINE='Lava Media research · Data: Dec 3, 2025 – Dec 3, 2026 · Updated Dec 31, 2026'
PUBLISHED='2026-12-31'; MODIFIED='2026-12-31'; UPDATED_LABEL='Dec 31, 2026'
TOP=['examples','lessons']; TOP_AFTER=None
NOINDEX=False
PERIOD='Data: Dec 3, 2025 – Dec 3, 2026'
SERIES='B2B video research · 10 of 10'
PR_LABELS=('promoted','organic by our rule')
HERO=dict(num='98%',pp='38 promoted videos',po='791 organic videos',cap_mid='bring <strong>98% of views</strong>. The',cap_end='share the remaining 2%.',paid=98)
NAV=[('examples','Video examples'),('lessons','What to borrow'),('card','Brand card'),('ecosystem','Ecosystem'),('funnel','Goals and funnel'),('volume','Budget'),('numbers','Strategy in numbers'),('commercials','Campaigns and TV'),('sports','Sponsorships'),('youtube-ads','YouTube ads'),('youtube','YouTube channels'),('live','Live streams'),('linkedin','LinkedIn'),('instagram','Instagram'),('other','Other platforms'),('website','Website'),('messages','Messages'),('creative','Creative'),('faq','FAQ'),('methodology','Methodology')]

PLATFORMS=[
('yt','YouTube, 4 channels','829','videos a year','12.0M views; 96.5% from 36 promoted videos. Own videos are an archive; reach is bought.',('16:9',96.5),'Share of views from promoted videos'),
('yt','YouTube, unlisted ads','11','unlisted videos','≈9.1M views: government work, AI for public services, toll roads.',('16:9',None),'Ads only, not on the channel'),
('ig','Instagram @deloitte','54','Reels a year','Median 26.9K views: Olympics, McLaren, WNBA, trade shows.',('9:16',None),'No Reel falls under the rule'),
('li','LinkedIn Deloitte','17 / 100','posts are video (4 weeks)','23.3M followers. Short AI videos, McLaren, hiring; 188 ads over 30 days.',('1:1',None),'LinkedIn does not disclose views'),
('web','Website deloitte.com','17 / 62','checked pages carry video','A player on 10 pages, ≈19% of the traffic of the checked pages excluding home pages.',('web',None),'Traffic is a Semrush estimate'),
('tw','X, TikTok, Facebook','0','posts on X in the window','X 559K, Facebook 1.6M followers. TikTok only for countries of the network.',('empty',None),'Nothing to measure'),
]

STORYBOARDS=[
dict(n='01',tab='From Problem to AI That Works',title='Forward Deployed Engineering — From Problem to AI That Works, 66 s',meta='@DeloitteUS · 2.47M views · promoted',yt='IkxtSjeJVUc',dur=66,beats=[(0,'0:00','Texts “Cool demo”, “Now what?” on a black screen and a close-up of a banknote: the problem is pilots with no return.'),(15,'0:15','“We started building with you, from the inside”.'),(31,'0:31','“No vague roadmaps”, then the results in words: faster deployment, applied AI, productivity growth.'),(47,'0:47','The logo.')],principle='Argue with the viewer’s doubt in the first three seconds.'),
dict(n='02',tab='Predictive maintenance',title='How Predictive Maintenance Helped a Logistics Leader Reduce Downtime, 121 s',meta='@DeloitteUS · 1.92M views · promoted',yt='SQZJCTiH30M',dur=121,beats=[(0,'0:00','Aerial footage of a warehouse and a port; the voice: a breakdown “gives no warning”.'),(25,'0:25','An anonymous client.'),(30,'0:30','The title “Deloitte. | IBM.”, Maximo.'),(51,'0:51','How it works: sensors → AI → repair requests.'),(83,'1:23','Figures on screen: downtime −~20%, ≈45,000 hours, costs −~15%.')],principle='A case study without the client’s name, but with figures at the end.'),
dict(n='03',tab='Marketing Beyond with Visa',title='Marketing Beyond episode with Visa, 47 min',meta='@DeloitteDigital · 94K views · in the ads',yt='znl36gfFKhc',dur=2832,beats=[(0,'0:00','The host introduces the guest, a jingle.'),(63,'1:03','A personal story (fear of flying).'),(303,'5:03','Career turns.'),(926,'15:26','Experiments.'),(1071,'17:51','Visa’s marketing.')],principle='The guest’s human story before the business part.'),
dict(n='04',tab='CFOs and AI costs',title='Deloitte Insights — CFOs are talking about AI’s entire cost structure, 118 s',meta='@deloitteinsights · 133 views · organic',yt='37Yz8XbTBBQ',dur=118,beats=[(0,'0:00','A question as a title over the shot.'),(7,'0:07','A Deloitte expert.'),(42,'0:42','A second expert asks a question.'),(104,'1:44','“Learn more at Deloitte.com/financetrends”, “Together makes progress”.')],principle='A dialogue of two experts as a trailer for the research.'),
]
VIDEOS=[]; LINKS=[]
GAL_INTRO='{n} {b} videos on YouTube: the analyzed ones plus unlisted ads and sponsorship videos named in the report. Eight unlisted ads were not analyzed, so their passport has only the basics; three toll-road ads block playback on other sites and are left out.'

CARDS={
 'commercials':dict(img='c1',kicker='Sponsorship films, not TV',title='The last US TV spots date from 2023',stats=[('2016','“Look Again”, the start of Deloitte’s TV history in the US'),('0','spots from 2024–2026 found on iSpot'),('~90','searches a month for “deloitte commercial” (Semrush estimate)')]),
 'sports':dict(img='c2',kicker='Client first, logo second',title='Sponsorships as proof of capability',stats=[('3','McLaren series since January 2026: F1, IndyCar, WEC'),('18 of 54','Reels are about the Olympics'),('112K','views of the McLaren “quest” Reel')]),
 'youtube-ads':dict(img='c3',kicker='Google ad library',title='Three kinds of YouTube ads',stats=[('36 of 47','readable ad videos are podcast episodes'),('≈9.1M','views of 11 unlisted spots'),('17–25','likes on videos with 1.5–2M views')]),
 'youtube':dict(img='c4',kicker='Four channels',title='About 70 videos a month',stats=[('134–412','median organic views by channel'),('46.9K','subscribers of Deloitte US'),('1.4%','of Deloitte US views come from organic videos')]),
 'live':dict(img='c5',kicker='A side format of events',title='Hour-long recordings',stats=[('12','videos longer than an hour'),('139','median views'),('855','views of the largest broadcast')]),
 'linkedin':dict(img='c6',kicker='23.3M followers',title='Video is a minority',stats=[('17 of 100','posts are video'),('19','median likes per video'),('32 of 188','ads over 30 days are video')]),
 'instagram':dict(img='c7',kicker='54 Reels a year',title='A showcase for sponsorships',stats=[('26.9K','median views of a Reel'),('5.3×','more Reels a day during the Olympics'),('208K','views of the Milano Cortina summary')]),
}
VOLUME=None; LESSONS=None
KF=[('98%','of YouTube views from 38 promoted videos'),('32 of 33','podcast episodes found in the ad library'),('≈9.1M','views of 11 unlisted ads'),('90%','median stock share in product ads'),('252 vs 154','median views with and without a partner in the title'),('5.3×','more Reels a day during the Olympics'),('10 of 62','checked pages have a video player')]
FLOORS=[('Brand and sponsorships','IOC, McLaren Racing, WNBA, LA28','26.9K','median views of a Reel'),('Demand for services (US)','Forward Deployed Engineering, IBM Maximo, the public sector','≈9.1M','views of 11 unlisted ads'),('Expertise for marketers','the Marketing Beyond podcast','3.9M','views of 32 episodes in the ads'),('Expertise for executives','Deloitte Insights, webinars, event clips','412','median organic views on Deloitte Insights'),('Countries of the network','Ireland, Germany, the Netherlands, Israel, Canada','188','LinkedIn ads over 30 days')]
FLOORS_CAP='Five layers of Deloitte video, each with its own job. Left: a figure from the data.'
FUNNEL=[('Awareness',77),('Consideration',2),('Purchase',0)]
FUNNEL_UNIT='of 85 analyzed videos'
FUNNEL_CAP='Funnel stage of the 85 analyzed videos (Gemini tagging, only a benchmark); 4 more are recruiting and 2 other.'
PROMISES=[]
AFTER=['ecosystem','funnel']
LESSON_IMG=['l%02d'%k for k in range(1,8)]
EVO_FIRST='**NONE'
HOOKS_FIRST='**A host introduces'

# ---- video picks ----
MAIN_ACC='yt:DeloitteUS'
SPORT_BADGE='Official Partner'
FORMATS_NOTE='Instagram Reels and LinkedIn videos are not on YouTube, so they have no player here.'
HOOKS=[('host intro',['znl36gfFKhc']),(('logo/brand open','brand open'),['gBNjX6fmY0c']),('bold claim',['Y9oruqbR3TI']),(('pain point','problem'),['IkxtSjeJVUc']),('question',['37Yz8XbTBBQ']),('story',['lrG1dKo0TI8']),('visual stunt',['3YPrmI13OTU'])]
def FORMATS(C):
    return [('Deloitte US product ads',['IkxtSjeJVUc','SQZJCTiH30M','gBNjX6fmY0c','dWxQ75nih-k']),
            ('Marketing Beyond podcast',['YlIekzMu0qk','znl36gfFKhc','qeUJMwAGMbU','i0sAsqAZ0W0']),
            ('Other short YouTube videos',['37Yz8XbTBBQ','3YPrmI13OTU','1xeUieQsdSQ','_Lkh_HJUQJ8']),
            ('Video on the website',['q3h3R45soc8','ow7i3Kr2lBs'])]
def ORGANIC_ROWS(C): return []
def WSEL(C):
    return {
     'ecosystem':lambda:['Jfz-Sl5uirY','IkxtSjeJVUc','YlIekzMu0qk','U8V0zWhP8Kk'],
     'funnel':lambda:['SQZJCTiH30M','gBNjX6fmY0c','cYlAqUahYWw','3YPrmI13OTU'],
     'numbers':lambda:['IkxtSjeJVUc','Gw4R2MvEcAQ','YlIekzMu0qk','dsrtR9ucNrE'],
     'commercials':lambda:['NYxoTn8e83w','Jfz-Sl5uirY','IK9dhF-zD3E','HQC03EFzf9k'],
     'sports':lambda:['dsrtR9ucNrE','NYxoTn8e83w','Jfz-Sl5uirY','IK9dhF-zD3E'],
     'youtube-ads':lambda:['Gw4R2MvEcAQ','YQ55TqES1ko','TRHs2BDsm1s','CV-mg1OLcjM'],
     'youtube':lambda:['dsrtR9ucNrE','U8V0zWhP8Kk','NYxoTn8e83w','1xeUieQsdSQ'],
     'live':lambda:['7P7j5C8F3Cg','9HeHSbVE5o4','ow7i3Kr2lBs'],
     'website':lambda:['q3h3R45soc8','ow7i3Kr2lBs','37Yz8XbTBBQ','hrQ8-vDevIQ'],
     'messages':lambda:['IkxtSjeJVUc','GtZdeTNbYSA','qeUJMwAGMbU','NYxoTn8e83w']}
COMMERCIALS=('/commercials/deloitte/','All Deloitte commercials','The McLaren and Olympics films, the unlisted public-sector spots and the YouTube ads are on a separate page:')
