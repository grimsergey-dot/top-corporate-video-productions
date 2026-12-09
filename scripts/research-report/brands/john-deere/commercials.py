# Commercials gallery page for John Deere (scripts/research-report/gallery.py).
# Texts use {placeholders} that gallery.py fills from the data: n, unl, deere, dealer, upload, dealers_named.
SLUG='john-deere'                      # page lives at /commercials/<SLUG>/
REPORT='john-deere-video-marketing-strategy'
BRAND='John Deere'
TITLE='John Deere Commercials 2026: All {n} YouTube Ads With Air Dates'
DESC='Watch {n} John Deere commercials from 2026: the MLB spot, Gator XUV, “Still Running” and dealer ads, with US air dates, length, views and second-by-second breakdowns.'
H1='John Deere commercials 2026'
LEDE='Every John Deere commercial that ran on YouTube in the US from March to December 2026, in one place. {unl} of the {n} are unlisted and never appear on the @JohnDeere channel: we found them in Google’s ad library, recorded when each one ran and broke the main spots down shot by shot.'
BYLINE='Lava Media research · Updated Dec 9, 2026 · Data: Google Ads Transparency Center (US) and YouTube'
FACTS=['{n} commercials with US air dates','{unl} unlisted: not on the brand’s channel','23.4M views of the MLB spot']
HERO_ID='pP9MIa6ha9A'
HERO_CAP='The year’s biggest John Deere commercial is <b>“Take Me Out to the Ball Game”</b>: 30 seconds, unlisted, <b>23.4M views</b>. It ran in the US from May 4 to June 1, 2026, after Deere became the Official Tractor of MLB.'
# videos whose content we did not analyze: a short, sourced description
DESC_OVR={
 'pP9MIa6ha9A':'John Deere’s 30-second spot for its MLB partnership. Deere became the Official Tractor of MLB on March 31, 2026; per the league’s press release, the creative was made by Deere itself. The most watched John Deere video of the year.',
 '_QjMlKoxiQ0':'A seasonal 30-second spot that ran in September. A second version of the same spot earned another 737K views.',
 'Ka69ivZb4lE':None,
}
ALL_INTRO='All {n} commercials, one version per spot. Click any video to play it, see when it ran and save it to your brief. Analyzed spots also show a video passport: format, hook, structure and story beats.'
CATS=[('deere','John Deere spots'),('dealer','Dealer commercials'),('upload','Short cuts')]
CAT=lambda o:'deere' if o['au']=='John Deere' else ('upload' if o['au']=='Ad upload channel' else 'dealer')
def _newest(items,N):
    new=sorted([o for o in items.values() if o['fs'] and o['fs']>='2026-11-01' and o['cat']!='upload'],key=lambda o:o['fs'],reverse=True)
    still=[o for o in items.values() if o['cat']=='deere' and o['ls']>='2026-12-02']
    mon=lambda s:['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][int(s[5:7])-1]+' '+str(int(s[8:]))
    return ('The newest ads in Google’s library at our last check (December 3, 2026) are '+'; '.join(f'“{o["t"]}” by {o["au"]} (from {mon(o["fs"])})' for o in new)+'. '
            +'Deere’s own spots still on air in December: '+', '.join(f'“{o["t"]}”' for o in sorted(still,key=lambda o:-(o['v'] or 0)))+'. The biggest spot of the year, the MLB commercial “Take Me Out to the Ball Game”, ran from May 4 to June 1.')
EXTRA_N={'newest':_newest,'dealer':lambda items,N:N['c_dealer']}

_AIR_KEY='Spring belongs to the Gator XUV and the MLB launch, May to the MLB spot, summer to parts and dealer offers, September to “Get Ready for Fall”. {newmon} is when the most new commercials start: {newcnt} of the {n} on this page were first shown that month, {newdeal} of them from dealers.'
_AIR_NOTE='Bars show the first and last day Google’s ad library shows each ad in the US. The export covers ads first shown from March 2026, so an ad that started earlier appears from its first date in March. Our last check was December 3, 2026.'

_BREAK_KEY='Three of the year’s commercials, second by second: a Deere product spot, a Deere parts spot and the most watched dealer ad.'
_BREAK_IDS=['-MNRS-wS1H0','Ka69ivZb4lE','BmoOni4nW_k']

DEALER_CARD=dict(img='c3',kicker='Google ad library',title='Deere runs its dealers’ ads',stats=[('57 of 76','videos behind Deere’s YouTube ads belong to dealers'),('4,772','median views of a dealer video'),('28 of 42','analyzed dealer videos end with a call to action')])
DEALER_KEY='Most John Deere commercials on YouTube are not Deere’s own. {dealer} of the {n} on this page are dealer videos from {dealers_named} and others. They run from John Deere’s own ad account, apparently as cooperative advertising, and they sell: a price, a financing offer and a call to action.'
DEALER_POINTS=[
 '**A call to action.** In 28 of the 42 dealer videos we analyzed, most often to visit the website (16).',
 '**An offer on screen.** 20 of 42 show financing, a discount or another offer.',
 '**Logo first.** 14 of 42 open with a logo.',
 '**Stock music.** 41 of 42, by Gemini’s estimate.',
 '**Small, local reach.** The median dealer video has 4,772 views; the most watched is Ag-Pro’s 25-second compact tractor ad with 817K.',
]

CHANNEL_CARD=dict(img='c2',kicker='Official Tractor of MLB',title='Brand spots and creator collaborations',stats=[('17.2M','views of the @tj_therrien collaboration'),('1.21M','views of the MLB anthem “Every Inning. Every Day.”'),('783K','views of “absolute cinema” with the Chief Tractor Kid')])
CHANNEL_KEY='The commercials that do sit publicly on @JohnDeere are the MLB anthem “Every Inning. Every Day.” and short collaborations with creators. The anthem splits the screen between a tractor cab and a pitcher, with a voice-over about discipline and results. The six creator videos are short sketches of about a minute or less: three open with a joke, two with a visual stunt.'
CHANNEL_IDS=['IvXZhW-OZz0','PoBN4JQWksY','P-z6FHCHHKQ','ptAXJtklStY','lM5JM_n9maw','cHkHGK9W-bE','ejIMM0VCk9A']

SLOGAN_CARD=dict(img='c1',kicker='The slogan',title='Nothing Runs Like a Deere',stats=[('1,900','searches a month for “nothing runs like a deere” (US, Semrush)'),('2','2026 spots that end on the slogan: Gator XUV and 1 Series'),('880K','followers of @johndeere on TikTok, where it is the bio')])
SLOGAN_TEXT=[
 'John Deere’s slogan has not changed for decades. It plays on the words deer, the leaping deer on the logo, and Deere.',
 'In 2026 it stands in the end titles of the Gator XUV spot “Built for Any Kind of Work Day” and the 1 Series spot “Mt. Gravelmore”, next to the “America 250” mark for the US anniversary. It is also the bio of the brand’s TikTok account.',
]
SLOGAN_IDS=['uwIqI1q9r3o','-MNRS-wS1H0']

CAMPAIGN_KEY='The main campaign of 2026 is the MLB partnership. Classic TV has not gone anywhere: iSpot counts 181 national TV campaigns of the brand. The most award-winning story of recent years is not a spot but the creator campaign Chief Tractor Officer on TikTok (2024).'
CAMPAIGNS=[
 ('2021','“The Farm Must Go On”','Deere, in-house, with the Farm Rescue foundation','An entry in the Cannes Lions archive; per the case, +9% liking among a young audience, +10% trust'),
 ('2022–2024','TV spots “All Kinds of Fields”, “Get in the Seat”, “The Seed of an Idea”, 6 Series “Work Hard”','EP+Co.; production of “All Kinds of Fields”: Impossible Objects','Spots in the iSpot database'),
 ('2023','“The Harmony of Working”','Sound: Duotone','An entry in the Cannes Lions archive'),
 ('2024','Chief Tractor Officer: a contest for the role of “chief tractor driver” with quarterback Brock Purdy, the launch of the TikTok account','The Goat Agency','Per the WARC/MMA Smarties case (Gold): 500K+ new TikTok followers, 83.5M views, +9.5% admiration for the brand among Gen Z'),
 ('November 2024','A continuation with a young creator as the Chief Tractor Kid','—','His videos are the biggest Reels of the year'),
 ('March 2026','Building America Excavator Contest at the ConExpo show','PR: imre','10 videos on the channel in the first week of March'),
 ('March 31, 2026','MLB: John Deere, Official Tractor of MLB, a multi-year contract','Creative: Deere itself','The anthem “Every Inning. Every Day.” and the spot “Take Me Out to the Ball Game”'),
 ('August 2026','Brazil: a service and parts campaign with the singer Michel Teló','MAKE ID','A separate market, run through LinkedIn advertising'),
]
TV_POINTS=[
 '**181** national TV campaigns in the iSpot database all-time.',
 '**1,463 airings** over the last 30 days: the brand ranks 712th among iSpot advertisers by airings and 633rd by estimated spend. TV runs constantly, but in a small volume.',
 'In the same iSpot category: Kubota, Mahindra, Polaris, Yamaha, Kawasaki.',
]

FAQ=[
 ('What is the new John Deere commercial?','{newest}'),
 ('What is the John Deere baseball commercial?','“Take Me Out to the Ball Game”, a 30-second spot for the MLB partnership. John Deere became the Official Tractor of MLB on March 31, 2026. The spot is unlisted on YouTube; it ran in the US from May 4 to June 1, 2026 and has 23.4M views. Per the league’s press release, the creative was made by Deere itself. The public anthem “Every Inning. Every Day.” (65 seconds) has 1.21M views.'),
 ('What is John Deere’s slogan?','“Nothing Runs Like a Deere.” The slogan has not changed for decades and plays on deer, the animal on the logo, and Deere. In 2026 it closes the Gator XUV and 1 Series spots and is the bio of the brand’s TikTok account.'),
 ('Why can’t I find John Deere commercials on their YouTube channel?','Because they are uploaded as unlisted videos: {unl} of the {n} commercials on this page are available only by link. Google’s ad library (Ads Transparency Center) shows them; we collected them there and on dealer channels.'),
 ('Who makes John Deere commercials?','The TV spots of 2022–2024 were made with the agency EP+Co.; the creator campaign Chief Tractor Officer with The Goat Agency; PR is run with imre. The MLB campaign and “The Farm Must Go On” were made by Deere itself. Most YouTube ads are made by dealers and run from Deere’s ad account.'),
 ('Does John Deere have a Super Bowl commercial?','In reviews of Super Bowl LX advertising (February 8, 2026), including the Farms.com review of rural-themed advertising, we did not find a John Deere spot. The year’s main sports bet is baseball (MLB).'),
 ('How many TV commercials does John Deere have?','iSpot lists 181 national TV campaigns for John Deere all-time. Over the last 30 days the brand had 1,463 airings, 712th among iSpot advertisers by airings.'),
 ('How much does John Deere spend on advertising?','There is no exact data. By MediaRadar’s estimate, less than $100 million a year on digital, print and national TV advertising, with equipment sales of $38.9 billion in fiscal 2025.'),
]
METHOD=[
 '**Where the ads come from.** Google Ads Transparency Center, advertiser JOHN DEERE, US export of ads first shown from March 2026; our last check was December 3, 2026. The full report identifies 76 videos behind Deere’s YouTube ads, some of them only from card thumbnails. This page shows the {n} with US showing dates that can be played on the site.',
 '**What we left out.** {noemb} videos whose owners disabled embedding, and {dups} duplicate versions of spots already on the page (one version per spot).',
 '**Views and dates** are from the YouTube video pages on December 9, 2026. Views of unlisted ads include views from advertising.',
 '**Descriptions and passports** come from our AI analysis of each video (Gemini). Videos without a description were not analyzed.',
 '**External figures** (iSpot, WARC, MediaRadar, Semrush) are given by source and were not rechecked by us.',
]

AIR=dict(key=_AIR_KEY,note=_AIR_NOTE+' The busiest month is {busy}.',gantt=lambda o:o['cat']=='deere',gantt_h='John Deere’s own spots',primary=['deere'],legend=('John Deere spots','Dealer ads and short cuts'))
BREAK=dict(key=_BREAK_KEY,ids=_BREAK_IDS)
SECTIONS=[
 dict(id='dealers',nav='Dealer ads',chip='Dealer commercials',h2='Dealer commercials: Deere runs its dealers’ ads',key=DEALER_KEY,card=DEALER_CARD,points=DEALER_POINTS,auto=('dealer',4,'The most watched dealer commercials')),
 dict(id='channel',nav='Brand spots and creators',chip='On the channel',h2='Brand spots and creator collaborations on @JohnDeere',key=CHANNEL_KEY,card=CHANNEL_CARD,ids=CHANNEL_IDS),
 dict(id='slogan',nav='The slogan',chip='The slogan',h2='“Nothing Runs Like a Deere” in the 2026 commercials',card=SLOGAN_CARD,text=SLOGAN_TEXT,ids=SLOGAN_IDS),
 dict(id='campaigns',nav='Campaigns and TV',chip='Campaigns and TV',h2='John Deere advertising campaigns, 2021–2026',key=CAMPAIGN_KEY,md='| Year | Campaign | Who made it | What is known |\n|---|---|---|---|\n'+'\n'.join('| '+' | '.join(r)+' |' for r in CAMPAIGNS)+'\n### TV commercials per iSpot\n'+'\n'.join('- '+x for x in TV_POINTS)),
]
MORE_P='The John Deere video marketing report covers a year of YouTube, Instagram, LinkedIn and TikTok: what the brand promotes, what earns views organically, how the videos are made and what B2B marketers can copy.'
