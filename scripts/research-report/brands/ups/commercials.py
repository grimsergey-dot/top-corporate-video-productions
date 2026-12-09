# Commercials gallery page for UPS (scripts/research-report/gallery.py). Facts come from the UPS report and our data.
SLUG='ups'
REPORT='ups-video-marketing-strategy'
BRAND='UPS'
TITLE='UPS Commercials 2026: All {n} Ads, From Smart Network to Title Run'
DESC='Watch {n} UPS commercials from 2026: “UPS Smart Network”, the Fanatics Title Run spots, “Let Go With Confidence” and the unlisted holiday ads, with US air dates, views and breakdowns.'
H1='UPS commercials 2026'
LEDE='Every UPS commercial we found on YouTube in 2026, in one place. {unl} of the {n} are unlisted: UPS uploads its YouTube ads to the @UPS channel without listing them, so a viewer sees them only as advertising. We collected them from Google’s ad library, recorded when each one ran and broke the main spots down shot by shot.'
BYLINE='Lava Media research · Updated Dec 9, 2026 · Data: Google Ads Transparency Center (US) and YouTube'
FACTS=['{n} commercials and brand spots','{unl} unlisted: seen only as ads','21.8M views of “UPS Smart Network”']
HERO_ID='AEY5W9pq2d8'
HERO_CAP='The most watched UPS commercial of 2026 is <b>“UPS Smart Network”</b>, a 10-second spot from the “Network of the Future” campaign by The Martin Agency: <b>21.8M views</b>. On screen, a package moves through the network and the notification “RFID Confirmed Pickup” appears.'
SKIP=['A6DA8ebRQwI','XHWxBM3wh_s','BnyEtDxsO5I','n8t22OqcXzM','mjkfUamA86k','aTXjonfgYHk','V1S4YmY_iwo','hHgGohcsOvE','3JQfxIh6NTg']   # B2B service films, non-English versions and Shorts
EXTRA_IDS=['6vgwu_6v3kc']
AU_OVR={'6vgwu_6v3kc':'UPS'}
TITLE_OVR={'MNI9FsVQ8qY':'UPS ad: automotive aftermarket (vertical, second cut)','hjqyH6rz1ro':'UPS ad: luxury and premium goods (second cut)','6vgwu_6v3kc':'KNICKS IN! Fanatics Presents: Title Run delivered by UPS'}
ALL_INTRO='All {n} commercials, one version per spot. Click any video to play it, see when it ran and save it to your brief. Analyzed spots also show a video passport: format, hook, structure and story beats.'
CATS=[('brand','Brand campaigns'),('sports','Title Run and sports'),('ads','Unlisted YouTube ads')]
def CAT(o):
    t=o['t']
    if 'Fanatics' in t or 'Championship' in t or 'Title Run' in t: return 'sports'
    if o['fs'] or t.startswith('UPS ad') or 'unlisted ad' in t: return 'ads'
    return 'brand'
AIR=dict(key='UPS runs short unlisted ads in waves: five 11-second spots from August 11, and a new series of ten 12–14-second ads from November 4, for the holiday shipping season. Of the two 18-second videos uploaded in October 2025, one still runs in December 2026.',
 note='Bars show the first and last day Google’s ad library shows each ad in the US; our last check was December 3, 2026. Ads that started before 2026 are drawn from January. The busiest month is {busy}.',
 gantt_h='Every UPS ad with US air dates')
BREAK=dict(key='Three UPS commercials, second by second: the Smart Network spot, a Title Run episode with Fanatics and a small-business customer story.',ids=['AEY5W9pq2d8','KnvUbMGsySM','4w_VnSIuJgk'])
SECTIONS=[
 dict(id='campaigns',nav='Campaigns and TV',chip='Campaigns and TV',h2='UPS advertising campaigns in 2026',
  key='In 2026 UPS has two lines: the technology campaign “Network of the Future” (The Martin Agency) and sports stories with drivers. On YouTube the campaigns live as short videos of 10–31 seconds. Some of the creative is older: the end titles of “UPS Smart Network” say “© 2024”, and those of “Let Go With Confidence” say “© 2023”.',
  card='commercials',md=('commercials','| Campaign','- **Old creative')),
 dict(id='sports',nav='Title Run and sports',chip='Sports',h2='Title Run and UPS sports commercials',
  key='For UPS, sport is not advertising at the stadium but delivery for fans. In the Fanatics series “Title Run”, a champion and a UPS driver bring gear and surprises to fans; every episode is real deliveries and unstaged reactions, and a UPS driver is always on screen by name.',
  card='sports',md=('sports','| Partner','- **Format.**')),
 dict(id='youtube-ads',nav='YouTube ads',chip='YouTube ads',h2='How UPS advertises on YouTube',
  key='UPS’s YouTube ads are short and unlisted: a viewer will not find them on the channel. A typical video is 11–18 seconds, almost all of them promise reliability, and none has a call to action.',
  card='youtube-ads',points=[
   '**How many.** Google’s ad library shows 30 UPS video ads on YouTube since September 2023: 22 from UPS Professional Services, Inc. and 8 from United Parcel Service, Inc.',
   '**Unlisted.** All 22 videos whose pages we opened are unlisted uploads; 21 sit on the @UPS channel.',
   '**Length.** 16 of 22 are no longer than 18 seconds (most often 11), another 4 are 26–30 seconds.',
   '**Creative.** Of 19 analyzed ad videos, 16 promise reliability, all are aimed at awareness, none has a call to action; actors are in 13, a voice in only 3, there is no humor.',
   '**What is not in the library.** Not one of the channel’s public videos, including “UPS Smart Network”.',
  ]),
]
FAQ=[
 ('What is the new UPS commercial?','Since November 4, 2026 UPS has been running a new series of short unlisted ads of 12–14 seconds for the holiday shipping season; the newest at our last check (December 3, 2026) are {newest_list}. The best-known UPS video of the year is the short “UPS Smart Network” from the “Network of the Future” campaign (April 2026).'),
 ('Who makes UPS commercials?','The brand advertising is made by The Martin Agency (the production of the 2026 campaign is Framestore Pictures, director Anh Vu). The sports series “Title Run” is filmed by Fanatics Studios, director Eric Pankowski. The UPS Store, a separate franchise brand, has its own agency, Doner.'),
 ('What is UPS x Fanatics “Title Run”?','A six-episode series of 2026: the champion of the season, together with a UPS driver, delivers official gear to fans. The episodes come out on UPS’s YouTube and as joint publications with Fanatics on Instagram; the biggest is with Michigan (12.2M views on Instagram).'),
 ('What connects UPS and Liverpool FC?','UPS is the club’s official logistics and delivery partner: through UPS the club ships gear and merchandise to fans around the world. In video it looks like surprises for fans with the club’s players; 8 such Reels collected 11.4M views, 5 of them marked as paid partnership.'),
 ('Why can’t I find UPS commercials on the UPS YouTube channel?','Because UPS uploads its YouTube ads to the @UPS channel as unlisted videos: {unl} of the {n} commercials on this page are available only by link. The Google Ads Transparency Center shows them.'),
 ('Why do UPS videos with millions of views have almost no likes?','UPS hides likes on most of the channel’s videos, and ten videos with reach from 100K have reach tens of times above the usual for the channel. Such reach often comes from buys, but we did not find these videos in the Google ad library, so this is a hypothesis.'),
]
METHOD=[
 '**Where the ads come from.** Google Ads Transparency Center, advertisers UPS Professional Services, Inc. and United Parcel Service, Inc., US; our last check was December 3, 2026. We add UPS brand and Title Run spots published on the @UPS channel.',
 '**What we left out.** B2B service films, non-English versions and funny Shorts (they are in the full report), and {dups} duplicate versions of spots already on the page (one version per spot).',
 '**Views and dates** are from the YouTube video pages on December 9, 2026. Views of unlisted ads include views from advertising.',
 '**Descriptions and passports** come from our AI analysis of each video (Gemini). Videos without a description were not analyzed.',
 '**External facts** (agencies, directors, campaign dates) are given by source and were not rechecked by us.',
]
MORE_P='The UPS video marketing report covers a year of UPS video: 127 YouTube videos, 76 Reels, LinkedIn and unlisted YouTube ads. What UPS promotes, what earns views on its own and what B2B marketers can copy.'
