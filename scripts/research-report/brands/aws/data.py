# Brand data for the report template (AWS). Content lives in content/*.md; this file holds structured blocks.
BRAND='AWS'
SLUG='aws-video-marketing-strategy'
TITLE='AWS Video Marketing Strategy: Ads, Commercials & Data (2026)'
DESC='We analyzed 2,515 AWS YouTube videos, 291 Reels, LinkedIn ads and TV commercials: what AWS pays to promote, what earns views, and what B2B marketers can copy.'
H1='AWS Video Marketing Strategy: Commercials, Ads and What Actually Earns Views'
LEDE='How does AWS use video marketing? We analyzed a full year of AWS video — 2,515 YouTube videos, 291 Instagram Reels, 122 LinkedIn video ads and its TV commercials. The short answer: AWS runs video like a media company. Most of its reach is paid, the best organic views come from developer education, and its brand line “AWS is How” has run since 2018. Here is what B2B marketers can copy.'
FACTS=['<b>36 of 2,515</b> videos drive <b>89%</b> of YouTube views','<b>$200M+</b> brand ad budget','Organic median: <b>~830</b> views']
BYLINE='Lava Media research · Data: Dec 3, 2025 – Dec 3, 2026 · Updated Dec 7, 2026'
TOP=['examples','lessons']
PERIOD='Data: Dec 3, 2025 – Dec 3, 2026'
SERIES='B2B video research · 01 of 10'
HERO=dict(num='89%',pp='36 promoted videos',po='2,479 organic videos',cap_mid='bring <strong>89% of all views</strong>. The other',cap_end='share the remaining 11%.',paid=89)
STATS=[('97%','of Instagram views come from 148 promoted Reels out of 291','p'),('0.6–0.95M','views is where most promoted series episodes land','p'),('834','median organic views on the main channel, with 852K subscribers','o'),('3,321','median views on the developer channel: tutorials earn the best organic','o')]
NAV=[('about','About'),('card','Brand card'),('ecosystem','Ecosystem'),('funnel','Goals and funnel'),('volume','Volume'),('numbers','Paid vs organic'),('commercials','Commercials and TV'),('sports','Sports'),('youtube-ads','YouTube ads'),('youtube','YouTube channels'),('twitch','Twitch'),('linkedin','LinkedIn'),('instagram','Instagram'),('other','Other platforms'),('website','Website'),('messages','Messages'),('creative','Creative'),('lessons','What to borrow'),('examples','Video examples'),('faq','FAQ'),('methodology','Methodology')]
PLATFORMS=[
('yt','YouTube · 5 channels','2,515','videos a year, about 210 a month','57% are conference recordings. Median of all videos: 870 on the main channel, 3,321 on the developer channel.',('16:9',89),'89% of views from 36 promoted videos'),
('ig','Instagram','291','Reels a year, about 24 a month','Median 2.8M views and roughly 5.2B in total. Reach is mostly paid.',('9:16',97),'97% of views from 148 promoted Reels'),
('li','LinkedIn','124 + 122','video posts in 3.3 months, video ads in two weeks','65% of posts are video. Ads are 6-second stock-and-text clips with no voice; 87% are not targeted at the US.',('1:1',None),'LinkedIn does not disclose views'),
('web','Website','23 / 100','top pages carry video','A small player above the fold on product pages. Almost none on the “what is…” pages that bring the most search traffic.',('web',None),'Player takes 3–12% of page height'),
('tv','TV and brand','$200M+','brand budget, per an AWS job listing','“AWS is How” in 2025, “AI is how” in 2026, the AWS Quick launch in November. Real customers and sports, 10+ markets.',('16:9',None),'TV impressions not measured'),
('sp','Sports','5','leagues','F1, NFL, NBA and WNBA, Bundesliga, PGA TOUR. The “powered by AWS” stats shown on air are the AI demo.',('sport',None),'League broadcast reach not measured'),
('tw','Twitch','119,784','followers','Weekly long-form shows plus re:Invent live: 80–266K views per conference stream.',('twitch',None),'A view is any stream open'),
('tt','TikTok','0','videos','The handle is reserved, the account is empty. Vertical video lives on Instagram and LinkedIn instead.',('empty',None),'Not in use'),
]
STORYBOARDS=[
dict(n='01',tab='AWS is How',title='AWS is How, 30 sec (TV version for Japan)',meta='No narrator, only titles and retro rock',yt='AJ4GEXXtlGM',dur=30,beats=[(0,'0:00','Neon AWS logo in a server room.'),(3,'0:03','Examples from life: BMW “one-touch” parking, streaming “anywhere”.'),(14,'0:14','A family watches F1; an overtake prediction and lap counter sit over the broadcast.'),(21,'0:21','AWS neon on a rooftop at sunset and the line “AWS is how”.')],principle='Three everyday scenes; in each, an invisible technology becomes visible.'),
dict(n='02',tab='Sports leagues',title='AWS AI: How the World’s Biggest Sports Leagues Innovate, 31 sec',meta='Male narrator, epic music, 12 cuts',yt='9QTr7GxwI4M',dur=31,beats=[(0,'0:00','A locker room with kits from different sports and AWS neon.'),(6,'0:06','Bundesliga: goal probability 2%.'),(9,'0:09','Formula 1: undercut threat 1.89 sec.'),(13,'0:13','NBA: shot difficulty 11%.'),(18,'0:18','PGA TOUR: make-cut probability 34.9%.'),(24,'0:24','Logos of the four leagues next to AWS.'),(28,'0:28','“AWS AI is how”.')],principle='Four proofs of four seconds each, every one a single number on screen.'),
dict(n='03',tab='Quick: firefighters',title='AWS Quick, “firefighters”, 30 sec',meta='Dialogue, quirky music, 13 cuts',yt='mluCuO9dL8k',dur=30,beats=[(0,'0:00','Firefighters at a burning building with a garden hose.'),(4,'0:04','They seriously discuss how to boost the pressure by pinching the hose with a finger.'),(18,'0:18','Cut to an office and the line “Professional work needs professional tools”.'),(26,'0:26','The AWS Quick logo and “The AI built only for work”.')],principle='Two thirds of the spot is a joke about the wrong tool; the last third carries it over to the office and the product.'),
dict(n='04',tab='LinkedIn 6-sec ad',title='LinkedIn ad “Run-Ready AI”, 6 sec (Spanish version)',meta='One shot, no voice',yt=None,dur=6,beats=[(0,'0:00–0:03','A fast car; over it a line appears one word a second (“Move to first-class AI”).'),(4,'0:04–0:05','The AWS logo and the campaign name.')],principle='A stock metaphor for speed + four words + a logo. The template is easy to translate into any language.'),
dict(n='05',tab='Think Quick trailer',title='“Think Quick”, Instagram trailer, 32 sec',meta='Burned-in captions, 14 cuts',yt=None,dur=32,beats=[(0,'0:00','Title card “5 AWS Marketing Interns / 1 Problem / 5 Days”.'),(6,'0:06','The interns one by one, each with a title card for their role on the team.'),(11,'0:11','Stress and a counter: “1 day down / 0 solutions”.'),(27,'0:27','“Think Quick — coming soon to Prime Video and YouTube”, the Quick logo and the web address.')],principle='A reality-show format. On the AWS site it is called “An AWS Original Series”: five interns build a marketing campaign in five days with Quick alone.'),
dict(n='06',tab='Customer story',title='Neovance customer story, 2:47',meta='Interview, inspiring music, about 60 cuts',yt='-X9CV9z2ty4',dur=167,beats=[(0,'0:00','The stakes: a dosing error can cost a life.'),(23,'0:23','Who Neovance are, and their mission.'),(39,'0:39','The solution — Amazon Connect.'),(43,'0:43','The pain of the old phone system.'),(67,'1:07','How it is now: speed, AI agents.'),(145,'2:25','The story of one patient’s family.')],principle='Stakes → company → solution → pain → result → human story. The solution is named at second 39, before the pain is told.'),
dict(n='07',tab='Explainer',title='GenerAIly Speaking, “What is a token”, 5:52',meta='Two hosts, a digital whiteboard',yt='NtJuFSOcZfk',dur=352,beats=[(0,'0:00','A provocative question: how can a model that cannot count the letters “r” in “strawberry” be superintelligent?'),(11,'0:11','The hosts and the show are introduced.'),(100,'1:40','A restaurant metaphor on the whiteboard.'),(271,'4:31','Back to the opening question, and the answer.'),(339,'5:39','An invitation to keep watching.')],principle='The loop “question at the start, answer at the end” holds viewers to the finish.'),
dict(n='08',tab='Employee Reel',title='An employee explains a product, Instagram, 2:12',meta='Burned-in captions, 25 cuts',yt=None,dur=132,beats=[(0,'0:00','An unexpected fact about how Amazon prints books.'),(26,'0:26','The pain: coordinating many teams is hard.'),(53,'0:53','The solution on Amazon Q.'),(87,'1:27','A concrete example of time saved.'),(105,'1:45','The overall effect.')],principle='Amazon as its own customer — a story from the inside, told by an employee to camera.'),
]
VIDEOS=[
('AJ4GEXXtlGM','AWS is How, 30 sec (Japanese TV version)','TV, 2025 (uploaded by a third-party channel)','The main brand campaign: customers BMW and F1, localized for the market.'),
('9QTr7GxwI4M','AWS AI: How the World’s Biggest Sports Leagues Innovate','YouTube, July 2026','The “AI is how” sports spot: four leagues and their AI stats in 30 seconds.'),
('XLbS6lZQvbA','AWS Quick: monster-truck pit stop','YouTube ad, November 2026 (unlisted video)','Product advertising with actors and humor.'),
('-RXS0C9nrKU','Meet AWS Quick','YouTube, November 2026','A product launch: the story of one working day told through the interface.'),
('mKOpmGjAv2Q','Generating a new era at Formula 1','YouTube','A sports brand video: F1 on-air graphics as an AI demo.'),
('3Y1G9najGiI','Werner Vogels keynote, re:Invent','YouTube, events channel','The most watched video of the year (13.8M), a keynote with paid promotion.'),
('9hdjiFQV2rU','Cloud Report: Kiro','YouTube, main channel','A hosted series: a 7-minute product demo.'),
('NtJuFSOcZfk','GenerAIly Speaking: what tokens are','YouTube, main channel','A 6-minute explanation of an AI concept through a metaphor.'),
('Q-tYIAuv9WI','AgentCore for developers','YouTube, developer channel','A 22-minute tutorial, 1.12M views — the developer channel’s most popular video (promoted, judging by like rate).'),
('-X9CV9z2ty4','Neovance: a customer story','YouTube','A 3-minute documentary customer story.'),
]
LINKS=[('https://www.linkedin.com/ad-library/detail/1698135186','“AWS AI” campaign ad','LinkedIn ad library','A typical 6-second metaphor with no people and no call to action.'),('https://www.twitch.tv/aws/videos','AWS Cloud Report: Live from re:Invent 2026','Twitch','A multi-hour live broadcast from the conference.')]

# ---- illustrated scene cards: one per section, placed right after the key takeaway. Screens show a figure, never a video.
CARDS={
 'commercials':dict(img='tv',kicker='On TV since 2018',title='One line for eight years: “AWS is how”',stats=[('$200M+','brand advertising budget, per an AWS job listing'),('7','national TV spots in 2025–2026, all 30 seconds'),('12 markets','and 700+ assets from one modular shoot')],dark=('30 sec','every national TV spot')),
 'sports':dict(img='stadium2',kicker='Powered by AWS',title='The stat on the big screen is the ad',stats=[('5','leagues: F1, NFL, NBA and WNBA, Bundesliga, PGA TOUR'),('+3,274%','visits to the AWS NFL page after a Super Bowl weekend event'),('753 vs 887','median views: sports vs the rest on the main channel')],dark=('2%','goal probability, Bundesliga')),
 'youtube-ads':dict(img='player',kicker='Ad library',title='13 videos behind 120 ads',stats=[('12 of 13','ad videos are unlisted, shot only for advertising'),('11 of 12','have no call to action, only a logo and a tagline'),('16 days','median lifetime of an ad')],light=('AD','82','of 120 ads are for AWS Quick')),
 'youtube':dict(img='desk',kicker='Five channels',title='A storefront and a warehouse',stats=[('834','organic median views on the main channel'),('3,321','median views on the developer channel'),('692','median views on the events channel')],dark=('93%','of main-channel views from 25 videos')),
 'twitch':dict(img='stream',kicker='twitch.tv/aws',title='Long live shows feed short cut-downs',stats=[('119,784','followers'),('170–250K','views per stream on Twitch'),('1.9–4.1K','views for the same full streams on YouTube')],light=('LIVE','266K','views, day 1 of Cloud Report live from re:Invent')),
 'linkedin':dict(img='laptop',kicker='Short video first',title='Six seconds, no voice, no ask',stats=[('65%','of posts are video'),('122','video ads in the two weeks before re:Invent'),('87%','of video ads are not targeted at the US')],dark=('6 sec','median ad length')),
 'instagram':dict(img='ring',kicker='Reels',title='Two modes in one account',stats=[('2.83M','median views per Reel'),('160','Reels above 1M views'),('115','Reels below 200K views')],meter=(97,'of views from 148 promoted Reels'),narrow=True),
}
VOLUME=dict(num='3,000',cap='videos a year across all platforms',stats=[('2,515','YouTube videos, about 210 a month'),('912','videos uploaded by the events channel in one December'),('291','Instagram Reels, about 24 a month')])
# big figure + label for each key finding, in order; every figure is taken from the finding's own text
KF=[('2018','on TV since'),('5','leagues'),('2026','the year of the turn'),('89%','of YouTube views from 36 videos'),('912','videos in one December'),('93%','of main-channel views from 25 videos'),('3.3K','median views, developer channel'),('79%','of analyzed channel videos mention AI'),('27 of 47','videos work on awareness')]
# players shown in each section (ids from VIDEOS)
WATCH={'about':['AJ4GEXXtlGM','9hdjiFQV2rU','Q-tYIAuv9WI'],'ecosystem':['3Y1G9najGiI','NtJuFSOcZfk'],'funnel':['-RXS0C9nrKU','Q-tYIAuv9WI'],'volume':['3Y1G9najGiI','9hdjiFQV2rU'],'numbers':['9hdjiFQV2rU','Q-tYIAuv9WI'],'commercials':['AJ4GEXXtlGM','9QTr7GxwI4M','-RXS0C9nrKU'],'sports':['9QTr7GxwI4M','mKOpmGjAv2Q'],'youtube-ads':['XLbS6lZQvbA','-RXS0C9nrKU'],'youtube':['9hdjiFQV2rU','NtJuFSOcZfk','Q-tYIAuv9WI'],'twitch':['9hdjiFQV2rU'],'website':['-RXS0C9nrKU','-X9CV9z2ty4'],'messages':['-X9CV9z2ty4','NtJuFSOcZfk'],'lessons':['9QTr7GxwI4M','9hdjiFQV2rU','-X9CV9z2ty4']}
LESSONS=dict(img='team',title='Twelve lessons, five benchmarks, three budget levels',stats=[('12','lessons'),('5','benchmarks'),('3','budget levels')])
FLOORS=[('Brand','“AWS is where AI gets built”','13 videos','in 120 YouTube ads'),('Sports','prove AI with an example anyone gets','+3,274%','NFL page visits after an event'),('Conferences','product news, a knowledge library','13.8M','views of the Vogels keynote'),('Series and shows','regular attention','761K','median Cloud Report episode'),('Education','product adoption','3,321','median views, the highest'),('Social','frequency of contact','5.2B','Instagram views in a year'),('Performance','reminder, switching','163 ads','on LinkedIn before re:Invent'),('Website','explain the product in 2 minutes','23 of 100','top pages carry video'),('Conversion','sign-up or lead','~720 of 800','videos carry the link block')]
FUNNEL=[('Awareness',27),('Consideration',14),('Adoption',6),('Decision',0)]
PROMISES=[('Innovation',60),('Simplicity',46),('Saving time',27),('Revenue growth',21),('Security',11),('Saving money',11),('Sustainability',6)]

# picture for each of the lessons, in order
LESSON_IMG=['l%02d'%k for k in range(1,13)]


# ---- brand-specific video picks (moved out of build.py) ----
MAIN_ACC='yt:amazonwebservices'
FORMATS_NOTE='The 6-second LinkedIn ads and the vertical social videos are not on YouTube, so they have no player here.'
FUNNEL_UNIT='of 47 analyzed videos'
FUNNEL_CAP='Funnel stage of 47 analyzed YouTube videos (Gemini tagging; a hypothesis). The bottom is closed by the link block under the videos, not by video.'
PROMISES_CAP='Main promises across 99 analyzed own videos; a video can carry more than one.'
FLOORS_CAP='One building, nine floors: each layer of AWS video has its own audience and job. Left: what we measured on that layer.'
HOOKS=[('bold claim',['0MEVT3Dyel8']),(('pain point','problem'),['cgasBeoaYyc']),('host intro',['Cwjvn99FtlE']),('question',['NtJuFSOcZfk']),('humor',['zb8TdNJhZCk','mluCuO9dL8k'])]
def FORMATS(C):
    pick,VV,MAIN,ORG,re=C['pick'],C['VV'],C['MAIN'],C['ORG'],C['re']
    return [('Brand spot',['AJ4GEXXtlGM','9QTr7GxwI4M','3eOMTDFwArA','S2SwAOziwD4']),('Product advertising with humor (Quick)',['X93DOtA7dpA','mluCuO9dL8k','5SrEI09kKBo']),('Customer story',['-X9CV9z2ty4']+pick(lambda k,o:o['cat']=='stories' and MAIN(k,o) and k!='-X9CV9z2ty4',3)),('Hosted series (Cloud Report and others)',['9hdjiFQV2rU','NtJuFSOcZfk','c9kcdDJKqBs','oLLmYXP6pcc']),('Explainer and demo',['-RXS0C9nrKU','nbVJU3Egxbc']+pick(lambda k,o:o['cat']=='explainers' and MAIN(k,o) and k not in ('-RXS0C9nrKU','nbVJU3Egxbc'),2))]
def ORGANIC_ROWS(C):
    pick,VV,MAIN,ORG,re=C['pick'],C['VV'],C['MAIN'],C['ORG'],C['re']
    return [('Product announcement',lambda k,o:ORG(k,o) and re.match(r'(Introducing|Meet AWS|Announcing)',o['t'])),('Animated explainer / demo',lambda k,o:ORG(k,o) and o['cat']=='explainers' and o['kind']=='animation'),('Customer story',lambda k,o:ORG(k,o) and o['cat']=='stories'),('How-to (Knowledge Center and others)',lambda k,o:ORG(k,o) and o['cat']=='howto' and o['lang']=='en'),('Brand and social video',lambda k,o:ORG(k,o) and o['vt'] in ('Brand spot','Teaser','Employer brand')),('Opens with the viewer’s pain or problem',lambda k,o:ORG(k,o) and o['hk'] in ('pain point','problem')),('Opens with a logo or “brand presents”',lambda k,o:ORG(k,o) and o['hk'] in ('logo/brand open','brand open')),('Face on screen in the first 3 seconds',lambda k,o:ORG(k,o) and o['face'] is True),('No face in the first 3 seconds',lambda k,o:ORG(k,o) and o['face'] is False),('How-tos in Japanese and Spanish',lambda k,o:ORG(k,o) and o['lang'] in ('ja','es'))]
def WSEL(C):
    pick,VV,MAIN,ORG,re=C['pick'],C['VV'],C['MAIN'],C['ORG'],C['re']
    SPORT=re.compile(r'F1|Formula|NFL|NBA|Bundesliga|PGA|sport',re.I)
    return {'about':lambda:['AJ4GEXXtlGM','9hdjiFQV2rU','Q-tYIAuv9WI','-X9CV9z2ty4'],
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

# the brand's commercials gallery page (gallery.py): url, hero chip label[, intro sentence]
COMMERCIALS=('/commercials/aws/','All 11 AWS commercials')
