# Commercials gallery page for Comcast Business (scripts/research-report/gallery.py). Facts come from the Comcast Business report and our data.
SLUG='comcast-business'
REPORT='comcast-business-video-marketing-strategy'
BRAND='Comcast Business'
UPDATED_LABEL='Updated Dec 16, 2026'; MODIFIED='2026-12-16'
TITLE='Comcast Business Commercial 2026: Actor, Voice, {n} Spots'
DESC='The actor in the 2026 Comcast Business commercial is Liev Schreiber. See who voiced earlier ads, who “Carmen” is, and watch {n} spots with air dates and views.'
H1='Comcast Business commercials 2026: the actor, the voice and the spots'
LEDE='{n} Comcast Business commercials from 2025 and 2026 in one place: five public spots from the 2026 campaign with Liev Schreiber, the short ads for small businesses and two spots from the 2025 campaign. {unl} of the {n} are unlisted: they do not appear among the channel’s public videos. Below: who is on screen, whose voice it is, when the ads ran and how three of them are built, second by second.'
BYLINE='Lava Media research · Updated Dec 16, 2026 · Data: Google Ads Transparency Center (US), YouTube and iSpot'
FACTS=['{n} commercials, one version per spot','{unl} unlisted: not among the channel’s public videos','5 public spots from the 2026 campaign']
HERO_ID='xJ0aK7PIIbM'
HERO_CAP='The actor in the 2026 Comcast Business commercials is <b>Liev Schreiber</b>. <b>“Around the Globe”</b> is one of the first spots of the campaign “No One Does Business Like Comcast Business”, launched in March 2026; iSpot lists it as “Evolving Fast”.'
TITLE_OVR={'wTIvSeAxV_8':'Does It All','w5mf3Pmu3Vo':'Total Solutions Advantage','fJPNXwcNjaQ':'Carmen: how to get up to $1,500 in prepaid cards'}
AU_OVR={'I-lJVqRirgQ':'@ComcastBusiness','wTIvSeAxV_8':'@ComcastBusiness','w5mf3Pmu3Vo':'@ComcastBusiness','Lp7_eTESC0Y':'@ComcastBusiness','0g7Y5LOnG8M':'@ComcastBusiness','Sufhcx5EY8c':'Ad upload channel'}
DESC_OVR={'Lp7_eTESC0Y':'The 15-second version of the brand spot from the 2025 campaign “Powering the Engine of Modern Business”. Probably ran as an ad (a hypothesis).','0g7Y5LOnG8M':'The 15-second PGA version from the same 2025 campaign.'}
ALL_H2='{n} Comcast Business commercials to watch'
ALL_INTRO='{n} commercials from 2025 and 2026, one version per spot. Click any video to play it, see when it ran and save it to your brief. Analyzed spots also show a video passport: format, hook, structure and story beats.'
CATS=[('tv','2026 campaign spots'),('ads','YouTube ads for small businesses'),('camp2025','2025 campaign')]
def CAT(o): return o['rc']
AIR=dict(key='The short YouTube ads run in flights. “Reliability Machine”, “Total Solutions Advantage” and “Five-Year Price Lock” were last seen on May 1, 2026. “Does It All” with Carmen took over in July and was still running at our last check.',
 h2='When the Comcast Business YouTube ads ran in 2026',
 note='Bars show when Google’s ad library shows the ads in the US; our last check was December 3, 2026. An ad in the library can change its video, so a bar starts on the first day in the library or on the day the video was uploaded, whichever is later. Ads that started before 2026 are drawn from January. Times are in UTC: the ads last seen on May 1 ended on the night of April 30 to May 1. Dates are for the version shown on this page; other versions may have run earlier. TV airings are not in this chart.',
 gantt_h='Four YouTube ads with US air dates')
BREAK=dict(key='Three Comcast Business commercials, second by second: a spot for large companies, a spot for small businesses and a 15-second YouTube ad.',ids=['qx8My78uK2s','fJPNXwcNjaQ','I-lJVqRirgQ'])
SECTIONS=[
 dict(id='actors',early=True,nav='Actors',chip='Actors',h2='Who is the actor in the Comcast Business commercial?',
  key='Since March 2026 it is Liev Schreiber. Acting Magazine names other actors in earlier ads; the voice of the 2021, 2023 and 2025 campaigns was Josh Brolin. “comcast business commercial actor” gets about 720 searches a month in the US, more than “comcast business commercial” itself, about 170 (Semrush estimates).',
  card=dict(img='c1',kicker='Most searched question',title='One actor leads the 2026 campaign',stats=[('~720','searches a month for “comcast business commercial actor” (Semrush estimate)'),('4','official spots on the channel where a source names Schreiber'),('0','of the three first spots name him in the title or description')]),
  md='''| Commercial | When | Who is on screen | Source |
|---|---|---|---|
| “Around the Globe” (iSpot: “Evolving Fast”) | March 2026 | Liev Schreiber | [shots](https://shots.net/news/view/no-one-does-business-like-comcast-business) |
| “Powering the Sportsverse” (iSpot: “27 Human Emotions”) | March 2026 | Liev Schreiber | [iSpot](https://www.ispot.tv/ad/gBPz/comcast-business-27-human-emotions) |
| “Orchestration” (iSpot: “Moving Parts”) | March 2026 | Liev Schreiber | [shots](https://shots.net/news/view/no-one-does-business-like-comcast-business) |
| “Carmen: Total Solutions Advantage”, “Carmen: $1,500” | July–August 2026 | Liev Schreiber and Carmen, a small business owner; we did not find the actress’s name in open sources | [iSpot](https://www.ispot.tv/brands/onC/comcast-business) |
| “A Fun Number” (internet) | September 2026 | Liev Schreiber | [iSpot](https://www.ispot.tv/ad/Sw2R/comcast-business-internet-a-fun-number-featuring-liev-schreiber) |
| “Business Grade” (Comcast Business Mobile) | October 2026 | An on-camera presenter; we have no source that names him | [YouTube](https://www.youtube.com/watch?v=Vc1rzu9x08A) |
| A commercial the article does not name | Not stated; the article is from December 7, 2025 | Mike Cabellon, actor and comedian, according to Acting Magazine; we have no other source | [Acting Magazine](https://actingmagazine.com/2025/12/comcast-who-is-the-new-actor-in-the-comcast-business-commercial/) |
| “The Players: Trouble” | Not stated | Christopher McDonald, according to Acting Magazine, which cites iSpot; we have not checked the iSpot listing | [Acting Magazine](https://actingmagazine.com/2025/11/comcast-who-is-the-actor-in-the-comcast-business-commercial/) |
| “Powering the Engine of Modern Business” | March 2025 | Golfer Billy Horschel, Tom Watson and Rich Lerner; the voice is Josh Brolin | [press release](https://business.comcast.com/about-us/press-releases/2025/cb-highlights-tech-powering-modern-businesses-in-launch) |'''),
 dict(id='voice',early=True,nav='Voice',chip='Voice',h2='Whose voice is in the Comcast Business commercial?',
  key='In the 2026 brand spots Liev Schreiber speaks on camera, without a separate narrator. Before him the voice of the 2021, 2023 and 2025 campaigns was Josh Brolin. After the actor, the voice is the second most common question: 22 phrasings, about 470 searches a month in the US (Semrush estimates).',
  md='''| Commercial | Year | Whose voice | Source |
|---|---|---|---|
| “Around the Globe”, “Powering the Sportsverse”, “Orchestration” | 2026 | Liev Schreiber, speaking on camera | [shots](https://shots.net/news/view/no-one-does-business-like-comcast-business) for the actor; our video analysis for the on-camera speech |
| “Total Solutions Advantage”, 15 s ad | 2026 | A female voice-over; we have no name | Our video analysis |
| “Reliability Machine” and “Five-Year Price Lock”, 15 s ads | 2025–2026 | A male voice-over; we have no name | Our video analysis |
| “Powering the Engine of Modern Business” | 2025 | Josh Brolin | [press release](https://business.comcast.com/about-us/press-releases/2025/cb-highlights-tech-powering-modern-businesses-in-launch) |
| “Powering Possibilities” | 2024 | We found no voice credit | – |
| “Is it possible?” | 2023 | Josh Brolin | [LBB](https://lbb.lbbonline.com/news/comcast-business-offers-a-shot-of-can-do-optimism-in-latest-campaign) |
| The anthem about an unpredictable working day | 2021 | Josh Brolin | [LBB](https://lbbonline.com/news/comcast-shines-a-spotlight-on-the-unpredictable-nature-of-a-single-day-in-business) |'''),
 dict(id='campaigns',nav='Campaigns and TV',chip='Campaigns and TV',h2='Comcast Business campaigns and TV spots',
  key='The 2026 campaign is “No One Does Business Like Comcast Business” by Goodby Silverstein & Partners, with the first three spots directed by Dante Ariola (MJZ). In spring the spots spoke about scale, mostly for large companies; since July the same hero has been selling a plan to small businesses.',
  md=('commercials','| Year | Campaign','### Where the campaign leads'),
  md_subs=[('### TV spots over the window per iSpot','### TV spots on iSpot, December 3, 2025 — December 3, 2026'),('11 of them older than the window, so 13 is everything iSpot showed for the window','11 of them older than December 3, 2025, so 13 is everything iSpot showed for the year')]),
 dict(id='youtube-ads',nav='YouTube ads',chip='YouTube ads',h2='How Comcast Business advertises on YouTube',
  key='The Comcast Business YouTube ads we identified are 15 seconds long, made for small businesses and unlisted: they do not appear among the channel’s public videos.',
  card='youtube-ads',points=[
   '**How many.** We identified eight ad videos behind the Comcast Business ads in Google’s library; together they earned 2.19M views. On this page they are grouped into four spots: “Reliability Machine” has four versions, “Does It All” two.',
   '**One idea, three frames.** “Reliability Machine” exists in a horizontal, vertical and square version. The brand remakes the format for the placement rather than cropping one version.',
   '**What they say.** All seven analyzed videos start with a logo or the brand on screen and address a small business owner. They promise growth, reliability and savings.',
   '**The call to action.** A phone number, 1-800-501-6000, is on screen in 4 of 7.',
   '**The 31-million puzzle.** The unlisted 15-second “Anthem” of 2025 has 31.02M views. It looks like an ad, but we did not find it in Google’s library, so that it was advertising is a hypothesis.',
  ]),
 dict(id='golf',nav='Golf commercials',chip='Sports',h2='Comcast Business golf commercials and THE PLAYERS',
  key='Golf is the main sports bet: Comcast Business is an official partner of THE PLAYERS until 2030 and builds the tournament’s network. Three springs in a row its campaign has launched around the tournament.',
  card='sports',points=[
   '**2026.** “Powering the Sportsverse”: 27 human emotions in the stands and the network that serves 30+ venues in 10 leagues.',
   '**2025.** “Powering the Engine of Modern Business” had a PGA version and the golfer Billy Horschel, brand ambassador for two seasons ([press release](https://business.comcast.com/about-us/press-releases/2025/cb-highlights-tech-powering-modern-businesses-in-launch)).',
   '**2024.** “Powering Possibilities” with the spot “Impossible Shot” for THE PLAYERS, directed by Traktor, Stink Studios ([shots](https://shots.net/news/view/comcast-business-is-powering-possibilities)).',
  ],ids=['qx8My78uK2s','0g7Y5LOnG8M']),
]
FAQ=[
 ('Who is the actor in the Comcast Business commercial?','Since March 2026 it is Liev Schreiber. He leads the brand spots “Around the Globe”, “Powering the Sportsverse” and “Orchestration”, the “Carmen” spots for small businesses and “A Fun Number” about internet. In December 2025 Acting Magazine called the actor and comedian Mike Cabellon the face of the Comcast Business ads.'),
 ('Who is the woman in the Comcast Business commercial?','In the 2026 spots it is Carmen, the small business owner who “has to do it all” in the spots of July and August. We did not find the name of the actress who plays her in open sources; for the “Carmen” spots iSpot names only Liev Schreiber.'),
 ('Who is the voice in the Comcast Business commercial?','In the 2026 brand spots Liev Schreiber speaks on camera himself. Josh Brolin voiced the brand campaigns of 2021, 2023 and 2025. We have no voice credit for the 2024 campaign or for the short YouTube ads.'),
 ('Who is the actor in the Comcast Business Mobile commercial?','In “Business Grade” (October 2026) a presenter speaks on a park bench after a joke with a bunny filter on a phone. We have no source that names him.'),
 ('Is there a Comcast Business Olympics commercial?','Yes. iSpot published two cards in February 2026: “Olympics: Modern Businesses” on February 8 and “Olympics: The Boost Your Business Deserves” on February 11. We did not find them on the brand’s YouTube channel.'),
 ('What is the Comcast Business five-year price lock commercial?','“Five-Year Price Lock” is a 15-second unlisted YouTube ad about a price guarantee for five years. Google’s ad library showed it in the US until May 1, 2026; you can watch it on this page.'),
 ('What is the Comcast Business commercial with 27 human emotions?','It is “Powering the Sportsverse”, a 30-second spot of March 2026. It starts with black-and-white faces in the stands and names the brand at second 12: the network behind 30+ venues and 10 leagues.'),
 ('What is the song in the Comcast Business commercial?','For the 2026 spots whose cards we opened, iSpot did not identify the music. The 2021 anthem used “Baba O’Riley” by The Who.'),
 ('Who makes Comcast Business commercials?','The agency is Goodby Silverstein & Partners: it made all the brand campaigns of 2021 and 2023–2026 that we found. The three spots of March 2026 were directed by Dante Ariola, production company MJZ. Media buying is handled by Spark Foundry, according to iSpot.'),
 ('Does Comcast Business have a Super Bowl commercial?','We did not find a brand spot at the 2026 Super Bowl, but we did not check every ad break. The company said its network served NBCUniversal’s broadcast of the game.'),
 ('Where can I watch Comcast Business commercials?','The spots with Schreiber are public on the @ComcastBusiness channel. The short ads are unlisted: {unl} of the {n} commercials on this page do not appear among the channel’s public videos. iSpot keeps a list of the TV spots.'),
]
METHOD=[
 '**Where the commercials come from.** TV spots from the @ComcastBusiness channel; ads from a US export of Google’s ad library made on December 3, 2026 (advertiser Comcast Cable Communications Management, LLC; ads of Xfinity, Comcast Advertising, FreeWheel and DataBee are left out); two spots of the 2025 campaign from the channel’s public playlists.',
 '**What is missing.** iSpot lists 13 new TV spots for the year; those that are not on the official channel are in the table but not in the gallery. The ad library shows only part of its cards, so there may be more YouTube ads.',
 '**One version per spot.** Other versions of “Reliability Machine” and “Does It All” are in the full report.',
 '**Views and dates** are from the YouTube video pages on December 16, 2026. Views of unlisted videos accumulated over their whole lifetime and include views from advertising.',
 '**Descriptions and passports** come from our AI analysis of each video (Gemini), not checked by a human. The two spots of 2025 were not analyzed.',
 '**External facts** (actors, agencies, TV spots, search volumes) are given by source. Semrush figures are estimates.',
]
HERO_BTN='Watch all {n} commercials'
MORE_P='The Comcast Business video marketing report covers a year of video: 15 YouTube videos, 22 Reels, LinkedIn and unlisted YouTube ads. What the brand says to large companies and to small businesses, where the views are and what B2B marketers can copy.'
