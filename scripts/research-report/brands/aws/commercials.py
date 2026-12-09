# Commercials gallery page for AWS (scripts/research-report/gallery.py). Facts come from the AWS report and our data.
SLUG='aws'
REPORT='aws-video-marketing-strategy'
BRAND='AWS'
TITLE='AWS Commercials 2026: All {n} Ads, From “AI is How” to Quick'
DESC='Watch {n} AWS commercials from 2026: the “AWS AI is how” spots with Audi, PGA TOUR and the Bundesliga, the AWS Quick ads and sports spots, with US air dates, views and breakdowns.'
H1='AWS commercials 2026'
LEDE='Every AWS commercial we found on YouTube in 2026, in one place. {unl} of the {n} are unlisted: AWS shoots its ads separately from its channels, so they run only as advertising. We collected them from Google’s ad library, recorded when each one ran and broke the main spots down shot by shot.'
BYLINE='Lava Media research · Updated Dec 9, 2026 · Data: Google Ads Transparency Center (US) and YouTube'
FACTS=['{n} commercials and brand spots','{unl} unlisted: shot only for advertising','49.4M views of the top “AI is how” spot']
HERO_ID='qKikxovHuvY'
HERO_CAP='The most watched AWS commercial of 2026 is a 15-second <b>“AWS AI is how”</b> spot with Audi, the Bundesliga and GoDaddy: <b>49.4M views</b>. Like most AWS ads, it is unlisted and runs only as advertising.'
SKIP=['fexlVhT7BKI','FORNnxShuYo','mKOpmGjAv2Q']   # a 22-min GameDay episode, a 9-min event video, a 2024 F1 film
TITLE_OVR={'AJ4GEXXtlGM':'AWS is How (TV version for Japan)'}
AU_OVR={'AJ4GEXXtlGM':'Third-party upload (Japan TV)','bDQboMEGQl0':'AWS Developers'}
ALL_INTRO='All {n} commercials, one version per spot (AWS cuts most spots into 15- and 30-second versions; we keep the most watched). Click any video to play it, see when it ran and save it to your brief. Analyzed spots also show a video passport: format, hook, structure and story beats.'
CATS=[('ai','AWS AI is how'),('quick','AWS Quick'),('sports','Sports'),('other','Other ads')]
def CAT(o):
    t=o['t']
    if 'Quick' in t: return 'quick'
    if 'AI is how:' in t or t.strip()=='AWS AI is How' or 'AWS is How' in t: return 'ai'
    if any(w in t for w in ('NFL','fans','Sports','Bundesliga','FORMULA','F1')): return 'sports'
    if 'is how' in t.lower(): return 'ai'
    return 'other'
AIR=dict(key='AWS ads come in waves. The “AWS AI is how” spots start on July 27 and run to December; the AWS Quick launch adds new spots from November 9; the firefighters spot appears on December 1, on the eve of re:Invent.',
 note='Bars show the first and last day Google’s ad library shows each ad in the US; our last check was December 3, 2026. The busiest month is {busy}.',
 gantt_h='Every AWS ad with US air dates')
BREAK=dict(key='Three AWS spots, second by second: the TV version of “AWS is How”, a sports spot and an AWS Quick ad with firefighters.',ids=['AJ4GEXXtlGM','9QTr7GxwI4M','mluCuO9dL8k'])
SECTIONS=[
 dict(id='campaigns',nav='Campaigns and TV',chip='Campaigns and TV',h2='AWS advertising campaigns, 2023–2026',
  key='AWS brand advertising is built on one line, “AWS is How”, and one type of proof: well-known companies and leagues, and what AWS AI does for them. Brand spots carry no jokes; humor lives in the product advertising for AWS Quick. The line has been the AWS TV tagline since November 2018, and in 2026 it became “AWS AI is how”.',
  card='commercials',md=('commercials','### Campaigns, 2023–2026','### Where the campaign sends the viewer')),
 dict(id='sports',nav='Sports',chip='Sports',h2='Sports in AWS commercials',
  key='Sports is AWS’s way to show a complex product, AI on real-time data, to people who do not write code. AWS builds the stats that leagues show on air, and those stats become the advertising: in the 2026 “AI is how” spots, Bundesliga goal probability and PGA TOUR make-cut probability stand next to business customers.',
  card='sports',md=('sports','### Partnerships','### How sports turns into video')),
 dict(id='youtube-ads',nav='YouTube ads',chip='YouTube ads',h2='How AWS advertises on YouTube',
  key='AWS shoots its YouTube ads separately from its channel videos, in a different tone, and almost never asks the viewer to do anything.',
  card='youtube-ads',points=[
   '**Scale.** We collected 120 ads (the collection ceiling), but behind them are only 13 unique videos. The same videos run in dozens of ads with different targeting. The median lifetime of an ad is 16 days, the maximum 129.',
   '**What is advertised.** AI products: AWS AI, Amazon Q, Quick, Builder Center. Of 12 analyzed videos, 10 are staged ad spots of 15–30 seconds; actors appear in 9 and humor in 6.',
   '**Call to action.** In 11 of 12 videos there is none at all, only a logo and a tagline. The single video with a call is a 26-second “Start here” teaser.',
   '**Separate production, not cut-downs.** 12 of 13 ad videos are not published on AWS channels: they are unlisted videos shot for advertising.',
  ]),
]
FAQ=[
 ('What is the new AWS commercial?','The newest AWS ads at our last check (December 3, 2026) are the AWS Quick spots: {newest_list}. AWS Quick is the company’s first campaign for the product, and its spots use absurd humor: a monster-truck pit stop with a bicycle pump, firefighters with a garden hose, road workers painting lines in watercolor.'),
 ('Who makes AWS commercials?','The “AWS is How” campaign (2025) was made by the London agency Hijinks; the director was Sam Brown and the production company Rogue Films. The “Business Transformed” campaign (2023) was made by the London agency Joint, directed by Ian Pons Jewell. The agencies behind the 2026 campaigns are not named in public sources.'),
 ('What is the AWS tagline now?','The brand line is “AWS AI is how”. In social advertising it is “AWS AI: Complete. Proven. Ready.”. AWS Quick uses “The AI built only for work”.'),
 ('Why can’t I find AWS commercials on the AWS YouTube channel?','Because most of them are uploaded as unlisted videos: {unl} of the {n} commercials on this page are available only by link. AWS shoots its ads separately and runs them through Google Ads; the Google Ads Transparency Center shows them.'),
 ('What songs are in AWS commercials?','Per the iSpot TV catalog, the “AWS Is How” spot (June 2025) uses a song by The Rolling Stones, the AWS AI spots “Moving Business Forward” and “Helping Businesses Think Bigger” (2026) use songs by Bruno Mars, and “Leading Innovation in Sports” uses a song by Lil Nas X and Jack Harlow.'),
 ('Which sports leagues appear in AWS ads?','Formula 1 (partner since 2018), the NFL (since 2017, Next Gen Stats), the Bundesliga (since 2020), the PGA TOUR (since 2021), and the NBA and WNBA (since October 2025). The 2026 “AI is how” spots show Bundesliga goal probability and PGA TOUR make-cut probability.'),
 ('Does AWS have a Super Bowl commercial?','Not in the sources we found. AWS used Super Bowl weekend for a closed event for company executives.'),
 ('How much does AWS spend on advertising?','There are no official figures. An AWS job listing describes global brand advertising as a budget of more than $200 million.'),
]
METHOD=[
 '**Where the ads come from.** Google Ads Transparency Center, advertiser Amazon Web Services, US; our last check was December 3, 2026. We add AWS brand spots published on its channels and the TV version of “AWS is How” uploaded by a third party, which the report analyzes.',
 '**What we left out.** A 22-minute GameDay episode and a 9-minute event video that appear among promoted videos, a 2024 Formula 1 film, and {dups} shorter or duplicate versions of spots already on the page (one version per spot).',
 '**Views and dates** are from the YouTube video pages on December 9, 2026. Views of unlisted ads include views from advertising.',
 '**Descriptions and passports** come from our AI analysis of each video (Gemini). Videos without a description were not analyzed.',
 '**External facts** (iSpot, Adweek, DesignRush, award entries) are given by source and were not rechecked by us.',
]
MORE_P='The AWS video marketing report covers a year of AWS video: 2,515 YouTube videos, Twitch, 291 Reels, LinkedIn and TV. What AWS pays to promote, what earns views on its own and what B2B marketers can copy.'
