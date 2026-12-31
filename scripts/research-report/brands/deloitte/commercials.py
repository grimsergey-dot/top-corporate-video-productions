# Commercials gallery page for Deloitte (scripts/research-report/gallery.py). Facts come from the Deloitte report and our data.
SLUG='deloitte'
REPORT='deloitte-video-marketing-strategy'
BRAND='Deloitte'
UPDATED_LABEL='Updated Dec 31, 2026'; MODIFIED='2026-12-31'
TITLE='Deloitte Commercials 2026: McLaren, Olympics, {n} Ads'
DESC='Deloitte commercials and YouTube ads of 2026: McLaren “Quest”, The First Effect, unlisted public-sector spots and AI service ads. Watch {n} videos with views.'
H1='Deloitte commercials 2026: McLaren, the Olympics and the YouTube ads'
LEDE='{n} Deloitte commercials and YouTube ads from 2025 and 2026 in one place: the sponsorship films with McLaren and the Olympics, {unl} unlisted spots for the public sector, the US practices’ ads for AI engineering services and the Marketing Beyond podcast episodes that ran as ads. Below: what each one says, how three of them are built, second by second, and which campaigns came before.'
BYLINE='Lava Media research · Updated Dec 31, 2026 · Data: Google Ads Transparency Center (Deloitte LLP, US), YouTube and iSpot'
FACTS=['{n} Deloitte commercials and ads to watch','{unl} unlisted: not among the channel’s public videos','No US TV spot found on iSpot since 2023']
HERO_ID='Jfz-Sl5uirY'
HERO_CAP='<b>“Quest”</b> is the 2026 film of the Deloitte and McLaren Racing partnership: McLaren CEO Zak Brown opens it, and the idea is the chase for motorsport’s “triple crown”. This 31-second cut is on @DeloitteUS.'
TITLE_OVR={'Jfz-Sl5uirY':'McLaren x Deloitte: On the quest for the biggest prize in motorsport'}
ALL_H2='{n} Deloitte commercials and YouTube ads to watch'
ALL_INTRO='{n} videos: sponsorship films, unlisted ads, the US practices’ service ads and podcast episodes that ran as ads. Click any video to play it and save it to your brief. Analyzed videos also show a video passport: format, hook, structure and story beats.'
CATS=[('ads','Unlisted public-sector ads'),('practice','AI and engineering service ads'),('sponsor','McLaren, Olympics, Team USA'),('podcast','Podcast episodes run as ads')]
def CAT(o): return o['rc']
BREAK=dict(key='Three Deloitte ads, second by second: an AI engineering ad, a case study with IBM and a podcast episode that ran as an ad.',ids=['IkxtSjeJVUc','SQZJCTiH30M','znl36gfFKhc'])
SECTIONS=[
 dict(id='mclaren',early=True,nav='McLaren',chip='McLaren',h2='The Deloitte McLaren commercial: “Quest”',
  key='Since January 7, 2026 Deloitte is Official Transformation Partner of McLaren Racing in Formula 1, IndyCar and the future WEC team. The film “Quest” opens with McLaren CEO Zak Brown, and the idea is the chase for motorsport’s “triple crown”. “deloitte mclaren” gets about 110 searches a month in the US (Semrush estimate).',
  card='sports',points=[
   '**The path of one story.** The partnership news on January 7, a booth with a McLaren car at the entrance to CES, the film “Quest” in spring, cuts for @DeloitteUS and Instagram on April 30 — May 1, a short LinkedIn video on November 20 ([McLaren](https://www.mclaren.com/racing/partners/deloitte/deloitte-expand-partnership-across-global-series/), [Marketing Brew](https://www.marketingbrew.com/stories/2026/02/05/deloitte-mclaren-sponsorship), [SI](https://www.si.com/onsi/f1/mclaren-and-deloitte-s-quest-is-about-more-than-speed)).',
   '**On Instagram** the 30-second Reel “Every business has its quest” earned 112K views with a 3.2% like rate. On LinkedIn the short McLaren video earned 425 likes, more than any other video in the collected LinkedIn sample.',
   '**Where it leads.** To the [McLaren sponsorship page](https://www.deloitte.com/us/en/about/sponsorships/mclaren-racing.html) with case studies: a digital twin, a Workday rollout in eight months, the circular economy.',
  ],ids=['Jfz-Sl5uirY','IK9dhF-zD3E','HQC03EFzf9k']),
 dict(id='olympics',early=True,nav='Olympics',chip='Olympics',h2='Deloitte Olympics commercials: The First Effect and Team USA',
  key='Deloitte has been a worldwide IOC partner since 2022 and, from Milano Cortina 2026, technology partner of the Games. The campaign The First Effect, made by Deloitte Digital Australia and New Zealand with the IOC, tells stories of athletes who became “firsts”. “deloitte olympics” gets about 110 searches a month in the US (Semrush estimate).',
  points=[
   '**On Instagram** 18 of Deloitte’s 54 Reels of the year are about the Olympics; during the Games Deloitte posted Reels 5.3 times more often than usual. The best is the summary of the Games, 208K views.',
   '**On YouTube** there are 8 Olympic videos over the year, and none was promoted. The most watched is a video about Team USA figure skater Isabeau Levito.',
   '**Team USA and LA28.** A seven-year contract since 2021: Deloitte is the official professional services provider ([SportBusiness](https://sponsorship.sportbusiness.com/2023/02/sport-has-transformed-societys-attitudes-towards-women-pete-giorgio-deloitte)).',
  ],ids=['NYxoTn8e83w','dsrtR9ucNrE']),
 dict(id='youtube-ads',nav='YouTube ads',chip='YouTube ads',h2='How Deloitte advertises on YouTube',
  key='Deloitte’s YouTube ads come in three kinds: whole podcast episodes of 16–47 minutes, public service ads from the US practices of 30–175 seconds, and unlisted spots of 15–30 seconds that are not on the channel.',
  card='youtube-ads',points=[
   '**Unlisted public-sector spots.** “Government technology” came out in five versions on one day, January 16, 2026: four different messages and a second cut of one of them. That this was a message test is a hypothesis. Videos with 1.5–2M views have 17–25 likes.',
   '**Service ads from the US practices.** Forward Deployed Engineering (“From problem to AI that works”), IBM Maximo (a predictive maintenance case study for an anonymous logistics company) and the Future of Engineering Studio. They are built mostly from stock and motion graphics under a voice-over.',
   '**Podcast episodes as ads.** 32 of the 33 Marketing Beyond episodes of the year were found in Google’s ad library; each earned 30–392K views.',
   '**Three toll-road ads** (“Future proofing tolling systems”, 15 seconds, May 2026) block playback on other sites, so they are not on this page.',
  ]),
 dict(id='campaigns',nav='Campaigns and TV',chip='Campaigns and TV',h2='Deloitte campaigns and TV spots',
  key='No global Deloitte TV campaign is visible in 2025–2026. The latest US TV spots that iSpot finds date from 2023: LA28 and the WNBA. Brand films are now made for sponsorships and for individual countries of the network.',
  card='commercials',md=('commercials','| Campaign','**Search demand')),
]
FAQ=[
 ('Does Deloitte have a TV commercial?','In the US Deloitte ran TV spots from 2016 to 2023, almost all tied to sponsorships: U.S. Open golf, Team USA, the WNBA, LA28. A search of iSpot found no spots from 2024–2026. Today the role of Deloitte advertising is played by YouTube ads and sponsorship films such as “Quest” with McLaren.'),
 ('What is the Deloitte McLaren commercial?','It is “Quest”, the 2026 film of the partnership with McLaren Racing. McLaren CEO Zak Brown opens it, and the idea is the chase for motorsport’s triple crown. A 31-second version is on @DeloitteUS, and a 30-second Reel on Instagram earned 112K views.'),
 ('What is the Deloitte Olympics commercial?','The campaign is The First Effect, made by Deloitte Digital Australia and New Zealand together with the IOC: stories of athletes who became “firsts”. It was launched 100 days before Paris 2024 and continued for Milano Cortina 2026.'),
 ('What ads does Deloitte run on YouTube?','Three kinds: whole episodes of the Marketing Beyond podcast, the US practices’ ads for AI engineering and solutions with IBM and AWS, and unlisted 15–30-second spots for the public sector.'),
 ('What is the Deloitte WNBA commercial?','Deloitte has been the WNBA’s official professional services provider since January 2020. Its US TV spots with WNBA stars, “The Real MVPs of Business” and “Boardroom Fantasy Draft”, date from 2022–2023 per iSpot. In 2025–2026 the WNBA appears in Deloitte’s Instagram, not in its YouTube ads.'),
 ('Who makes Deloitte commercials?','It depends on the campaign. The First Effect was made by Deloitte Digital Australia and New Zealand; Ireland’s “Number One Never Stops Challenging” by the agency Acne in Dublin with director Marcello Costa; Canada’s “Ambition Delivered” by an in-house team. For “Quest” with McLaren no agency is named in open sources.'),
 ('Where can I watch Deloitte commercials?','The service ads and sponsorship films are public on the @DeloitteUS and @Deloitte channels. The public-sector spots are unlisted: {unl} of the {n} videos on this page do not appear among the channel’s public videos.'),
]
METHOD=[
 '**Where the ads come from.** Google’s ad library for the advertiser Deloitte LLP (US), YouTube filter, December 3, 2025 — December 3, 2026: about 200 ads, 134 cards loaded, 47 with a readable video identifier. Sponsorship films come from the @DeloitteUS and @Deloitte channels.',
 '**What is missing.** The other 40 Deloitte advertiser accounts (by country and legal entity) were not examined video by video. We did not collect the dates each ad ran, so there is no air-date chart on this page. Three toll-road ads block playback on other sites.',
 '**Six public service ads** of Deloitte US could not be read in the library; they are counted as ads because their like rate is 0.000–0.009%.',
 '**Views and dates** are from the YouTube video pages on December 31, 2026. Views of ads include views from advertising.',
 '**Descriptions and passports** come from our AI analysis of each video (Gemini), not checked by a human. The unlisted spots and the sponsorship films were not analyzed.',
 '**External facts** (campaigns, agencies, TV spots, search volumes) are given by source. Semrush figures are estimates.',
]
HERO_BTN='Watch all {n} videos'
MORE_P='The Deloitte video marketing report covers a year of video: 829 YouTube videos on four channels, 11 unlisted ads, 54 Instagram Reels and LinkedIn. Where the views come from, what earns views organically, how the videos are made and what B2B marketers can copy.'
