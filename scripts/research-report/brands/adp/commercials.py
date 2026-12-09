# Commercials gallery page for ADP (scripts/research-report/gallery.py). Facts come from the ADP report and our data.
SLUG='adp'
REPORT='adp-video-marketing-strategy'
BRAND='ADP'
TITLE='ADP Commercials 2026: The 25th Hour and All {n} YouTube Ads'
DESC='Watch {n} ADP commercials running in 2026: “The 25th Hour” from The Next Anything, the RUN Powered by ADP payroll ads, new unlisted spots and #TeamADP golf, with US air dates and views.'
H1='ADP commercials 2026'
LEDE='Every ADP commercial we found running on YouTube in 2026, in one place. ADP’s advertising rests on long-lived videos: some of the spots on air in 2026 were uploaded in 2021–2025, and the new ones are unlisted 10–15-second cuts. We collected them from Google’s ad library and recorded when each one ran.'
BYLINE='Lava Media research · Updated Dec 9, 2026 · Data: Google Ads Transparency Center (US) and YouTube'
FACTS=['{n} commercials and brand spots','{unl} new unlisted cuts of 10–15 seconds','10.8M views of “The 25th Hour” in two versions']
HERO_ID='DHtyGTTt9vo'
HERO_CAP='ADP’s best-known commercial is <b>“The 25th Hour”</b> by Arnold Worldwide: a solar flare adds an hour to the day, and an office wonders what to do with it. It first came out in 2023 and was released on YouTube again in October–November 2026: the full version has <b>3.5M views</b>, the short one 7.2M.'
SKIP=['jPXCer8ZLqg','EnZGSuwN2P4']   # Tech Coach :15 (125 views); the short version of “The 25th Hour” (one version per spot)
ALL_INTRO='All {n} commercials, one version per spot. Click any video to play it, see when it ran and save it to your brief. Analyzed spots also show a video passport: format, hook, structure and story beats.'
CATS=[('brand','Brand campaign'),('smb','Small business and payroll'),('new','New unlisted cuts'),('golf','#TeamADP golf')]
def CAT(o):
    if o['rc']=='golf': return 'golf'
    if o['rc'] in ('campaign','smb') or 'Workforce Now' in o['t']: return 'brand'
    if o['unl']: return 'new'
    return 'smb'
AIR=dict(key='ADP keeps the same videos on air for months and years: “How to Run Payroll in Under 60 Seconds” has been in the library since January 2022, and three RUN Powered by ADP videos run from December 30, 2025 to December 2026. The new unlisted cuts come in short bursts, most of them in November 2026.',
 note='Bars show the first and last day Google’s ad library shows each ad in the US; our last check was December 3, 2026. Ads that started before 2026 are drawn from January. The busiest month is {busy}.',
 gantt_h='Every ADP ad with US air dates')
BREAK=dict(key='Two ADP commercials, second by second: the brand spot “The 25th Hour” and a RUN Powered by ADP product ad.',ids=['DHtyGTTt9vo','QNzyMdcC8GE'])
SECTIONS=[
 dict(id='campaigns',nav='Campaigns and TV',chip='Campaigns and TV',h2='ADP advertising campaigns',
  key='Since 2023 the ADP brand has rested on one platform, “The Next Anything” by Arnold Worldwide: funny videos about how “anything” can change work, and ADP, which is ready for it. We found no new brand videos in 2026: in October–November ADP released the 2023 “The 25th Hour” again.',
  card=dict(img='c1',kicker='The Next Anything',title='One platform since 2023',stats=[('7.2M','views of the 15-second “25th Hour” on @ADP (Dec 9, 2026)'),('3.5M','views of the full version'),('~170','searches a month for “adp commercial” (Semrush estimate)')]),
  md=('commercials','| Campaign','- **Where the campaign leads.**')),
 dict(id='golf',nav='#TeamADP golf',chip='Sports',h2='#TeamADP: golf in ADP’s videos',
  key='ADP’s sport is golf. Since 2022 the company has sponsored the #TeamADP team of PGA and LPGA players and builds video about decisions based on data on it: short segments like “Know Your Numbers”, where Sam Burns is quizzed on his own statistics.',
  card='sports',md=('sports','| What','- **On YouTube**')),
 dict(id='youtube-ads',nav='YouTube ads',chip='YouTube ads',h2='How ADP advertises on YouTube',
  key='ADP’s YouTube advertising rests on old videos: the ads known to us run public @ADP videos from 2021–2025, and what is new is unlisted videos of 10–15 seconds from 2026.',
  card='youtube-ads',points=[
   '**How many.** The Google library counter shows about 200 ADP, Inc ads on YouTube.',
   '**Old public videos.** 7 videos on @ADP from 2023–2025, 18–92 seconds long, carry the RUN Powered by ADP advertising; another 2 sit on the Roll by ADP channel, an app for small business.',
   '**New unlisted videos.** 12 unlisted videos of 10–15 seconds were uploaded through the ad account in 2026: one in February, one in June, the rest in October and November.',
   '**Not in the ads.** Not one of the 424 public @ADP videos published over the year is among the known ads.',
  ]),
]
FAQ=[
 ('What is ADP’s commercial now?','The main platform is “The Next Anything” by Arnold Worldwide. The best-known video is “The 25th Hour”: a solar flare adds an hour to the day. It came out in 2023 and appeared on ADP’s YouTube again in the autumn of 2026. The newest ADP ads at our last check (December 3, 2026) are {newest_list}.'),
 ('What is ADP’s 25th hour commercial about?','An extra hour appears in the world, and everyone decides what to do with it: a diner is open 25 hours, an office dreams of a nap, and an HR manager thinks about overtime. The ending: ADP is ready for any changes in work.'),
 ('Who makes ADP’s commercials?','Creative is Arnold Worldwide (Boston), production is Hungry Man, the director is Wayne McClammy, visual effects are The Mill. Media is Havas, sports marketing is Octagon.'),
 ('Did “The 25th Hour” work?','In its Cannes Lions entry ADP writes that over the first six weeks of the campaign brand familiarity grew by 7 points, ad awareness by 4 and favorability by 5. This is the company’s own data.'),
 ('Why does ADP sponsor golf?','The #TeamADP team is PGA and LPGA players, including Sam Burns and Céline Boutier. The company ties sport to its thesis about decisions based on data, and invites customers to tournaments.'),
 ('Where can I watch ADP commercials?','“The 25th Hour” and the RUN Powered by ADP ads are public on the @ADP channel. The new short spots are unlisted ({unl} on this page): they run only as advertising and are visible in the Google Ads Transparency Center.'),
]
METHOD=[
 '**Where the ads come from.** Google Ads Transparency Center, advertiser ADP, Inc, US; our last check was December 3, 2026. We add ADP brand spots and #TeamADP golf videos published on the @ADP channel.',
 '**What we left out.** Two ad videos whose pages do not open, a 15-second “Tech Coach” spot with almost no views, and the 15-second version of “The 25th Hour” (one version per spot) of spots already on the page (one version per spot).',
 '**Views and dates** are from the YouTube video pages on December 9, 2026; they differ from the numbers in the report, which were collected earlier. Views of ad videos include views from advertising.',
 '**Descriptions and passports** come from our AI analysis of each video (Gemini). Videos without a description were not analyzed.',
 '**External facts** (agencies, Cannes Lions entry, Semrush) are given by source and were not rechecked by us.',
]
MORE_P='The ADP video marketing report covers a year of ADP video: 424 YouTube videos, 176 Reels, LinkedIn and about 200 YouTube ads. What ADP promotes, what earns views on its own and what B2B marketers can copy.'
