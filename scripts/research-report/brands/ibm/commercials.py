# Commercials gallery page for IBM (scripts/research-report/gallery.py). Facts come from the IBM report and our data.
SLUG='ibm'
REPORT='ibm-video-marketing-strategy'
BRAND='IBM'
TITLE='IBM Commercials 2026: Campaigns, TV Spots and Brand Films'
DESC='IBM commercials in 2026: “Let’s create smarter business” with Lewis Hamilton, “Not Our AI Reality” at the Masters, Ferrari and US Open brand films, plus who makes IBM ads and why they are hard to find on YouTube.'
H1='IBM commercials 2026'
LEDE='IBM’s commercials run on TV and in tournament broadcasts, not on YouTube: “Let’s create smarter business” launched at the US Open, “Not Our AI Reality” at the Masters. IBM publishes almost none of its TV spots on its channels, and Google’s ad library shows no IBM video ads. Here are the {n} brand films IBM did publish in 2026, plus every campaign since 2022 with agencies, dates and TV spots.'
BYLINE='Lava Media research · Updated Dec 9, 2026 · Data: YouTube, iSpot (public pages), Google Ads Transparency Center'
FACTS=['2 TV campaigns: September 2025 and April 2026','0 IBM video ads on YouTube in Google’s library','{n} brand films on the @IBM channel']
HERO_ID='ZhhhY6fgnLo'
HERO_CAP='IBM’s most watched brand film of 2026 on YouTube is <b>“A tribute to the Tifosi”</b> with Scuderia Ferrari HP: a 4:44 film about Ferrari supporters. It has <b>35K views</b> on YouTube and 7.8M on Instagram, where IBM’s sports videos get most of their reach.'
HERO_BTN='Watch all {n} films'
ALL_H2='All {n} IBM brand films on YouTube in 2026'
ALL_INTRO='All {n} brand films and spots IBM published on YouTube in 2026. Click any video to play it and save it to your brief. Analyzed videos also show a video passport: format, hook, structure and story beats.'
CATS=[('sports','Ferrari and tennis'),('brand','Brand films')]
CAT=lambda o:'sports' if o['rc']=='sports' else 'brand'
BREAK=dict(key='Two IBM sports films, second by second: the Ferrari tribute to the Tifosi and the US Open spot.',ids=['ZhhhY6fgnLo','A8FRdxO_rAU'])
SECTIONS=[
 dict(id='campaigns',nav='Campaigns and TV',chip='Campaigns and TV',h2='IBM advertising campaigns, 2022–2026',
  key='IBM’s brand advertising lives on TV and in sports. Since 2022 the platform has been “Let’s create”, and since September 2025 “Let’s create smarter business”. The campaigns launch on air during the big tournaments where IBM is the technology partner: the US Open at the end of August and the Masters in April.',
  card='commercials',md=('commercials','| Campaign','**Where the campaign leads.**')),
 dict(id='sports',nav='Sports',chip='Sports',h2='Sports in IBM’s advertising',
  key='For IBM, sport is the brand’s main stage. IBM does not just place a logo but makes a digital product for the tournament: an app, AI commentary, an archive. IBM films sports stars not in ads but in challenges and backstage: Ferrari drivers play golf, a tennis player surprises fans.',
  card='sports',md=('sports','| Partnership','**How it is built in video.**')),
 dict(id='youtube-ads',nav='YouTube ads',chip='YouTube ads',h2='Why IBM commercials are hard to find on YouTube',
  key='In Google’s ad library there is almost no IBM video advertising on YouTube. The main advertiser, International Business Machines Corporation, has 41 ads on YouTube, and all of them are text: search ads for ibm.com about consulting and watsonx.',
  card='youtube-ads',points=[
   '**Video for ibm.com** in the library: 3 ads, all from third-party advertisers (Vox Media and Condé Nast). This looks like sponsored media content.',
   '**Divisions:** IBM iX Austria has about 42 ads on YouTube, IBM iX Germany about 4, IBM New Zealand 1.',
   '**A hypothesis.** The total view counter of the @IBM channel grew by 42.8M over the year, almost all in two jumps: +15.3M in December 2025 and +24.0M in March 2026, before the Masters and the launch of “Not Our AI Reality”. Possibly the brand spots run as unlisted videos of the channel, but we did not find them in the Google library.',
  ]),
]
FAQ=[
 ('What is IBM’s commercial now?','Since September 2025 the campaign “Let’s create smarter business” has been running. It debuted at the US Open, the voice-over is Lewis Hamilton, the agency is Ogilvy. In April 2026 the campaign “Not Our AI Reality” came out at the Masters: an executive is stuck in an “alternative AI reality”, and a colleague brings him back to where IBM has already implemented everything.'),
 ('Who makes IBM’s commercials?','The 2025 campaign was made by Ogilvy; the director is Adam Heshemi (production company Reset). For 32 years Ogilvy led IBM’s creative, and “Not Our AI Reality” is its last campaign for IBM. Since August 2026 the creative has been led by Stagwell (the agencies Anomaly and Code and Theory). The media agency, per iSpot, is Mindshare.'),
 ('Who is the voice in the IBM commercial?','In the “Let’s create smarter business” campaign (September 2025) the voice-over is Lewis Hamilton. The 2023 watsonx campaign “Your Business” was voiced by Oscar Isaac.'),
 ('Which IBM TV commercials aired in 2025–2026?','On iSpot’s public pages: “AI: Data” and “AI: Streamline” (August 2025), “Wimbledon: Context” (June 2025), “AI Conference” and “AI: Podcast” (April 9, 2026, for the Masters). Airings and spend are paid data, and we did not take them.'),
 ('Does IBM run commercials on YouTube?','In the public Google library, almost none. IBM’s main account has about 6K ads, 41 of them on YouTube, all text. We found no IBM video advertising on YouTube.'),
 ('How much does IBM spend on advertising?','Per IBM’s reporting (S&P Global data), advertising spend was $1.13 billion in 2025 against revenue of $67.5 billion. In 2021 it was $1.41 billion. The company does not disclose a separate figure for video.'),
 ('Why does IBM have so many videos about sports?','IBM is the technology partner of the Masters, the US Open and Wimbledon and of the Scuderia Ferrari HP team. On Instagram, sports Reels bring 88% of IBM’s views.'),
]
METHOD=[
 '**What is on the page.** Brand films and spots published on the @IBM channel in 2026 (sports and brand categories of our analysis). IBM’s TV spots are not published on its channels; third-party re-uploads are not included.',
 '**Ad library.** Google Ads Transparency Center, region “Anywhere”, YouTube, all dates since September 2023; the one video ad shown for an advertiser named “IBM” belongs to a third-party service, so we left it out.',
 '**Views and dates** are from the YouTube video pages on December 9, 2026.',
 '**Descriptions and passports** come from our AI analysis of each video (Gemini).',
 '**External facts** (iSpot, Ogilvy, Campaign, MediaPost, shots, S&P Global, Semrush) are given by source and were not rechecked by us.',
]
MORE_P='The IBM video marketing report covers a year of IBM video: 590 YouTube videos, 60 Reels, LinkedIn and TV campaigns. The IBM Technology channel, the Masters and Ferrari, and what B2B marketers can copy.'
