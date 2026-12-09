# Commercials gallery page for Salesforce (scripts/research-report/gallery.py). Facts come from the Salesforce report and our data.
SLUG='salesforce'
REPORT='salesforce-video-marketing-strategy'
BRAND='Salesforce'
TITLE='Salesforce Commercials 2026: MrBeast, Slack and All {n} Ads'
DESC='Watch {n} Salesforce commercials from 2026: the MrBeast Super Bowl spot, the Slack and Slackbot ads, Formula 1 with Daniel Ricciardo and Claudeforce, with US air dates, views and breakdowns.'
H1='Salesforce commercials 2026'
LEDE='Every Salesforce commercial we found on YouTube in 2026, in one place: the MrBeast Super Bowl campaign, brand spots and the Slack advertising that runs on YouTube all year. {unl} of the {n} are unlisted and never appear on the brand’s channels: we found them in Google’s ad library, recorded when each one ran and broke the main spots down shot by shot.'
BYLINE='Lava Media research · Updated Dec 9, 2026 · Data: Google Ads Transparency Center (US) and YouTube'
FACTS=['{n} commercials and brand spots','{unl} unlisted Slack and Salesforce ads','65.6M views of the MrBeast and Slack Short']
HERO_ID='Lp9OEfkWfLI'
HERO_CAP='The Salesforce Super Bowl LX spot <b>“MrBeast’s Vault”</b> aired on February 8, 2026 and launched a live puzzle game with a $1 million prize, with Slackbot as the players’ helper. On the @salesforce channel it has <b>525K views</b>; the campaign’s behind-the-scenes Short has 65.6M.'
SKIP=['WI2I67NAoTk','ChWNfycl6MA','IdltUMUrKas','NuLf0bVzOL0','FecnEVjMmkA','fg0dpaD7Qzc']   # the 15-second cut of “AI Made Easy”; philanthropy and education films, a 7-minute customer story
EXTRA_IDS=['o6vJ5LLv4q8']
AU_OVR={'OBQELGS13XA':'MrBeast','o6vJ5LLv4q8':'Salesforce'}
ALL_INTRO='All {n} commercials, one version per spot (Slack cuts many ads into 15- and 30-second versions; we keep the most watched). Click any video to play it, see when it ran and save it to your brief. Analyzed spots also show a video passport: format, hook, structure and story beats.'
CATS=[('mrbeast','MrBeast and Super Bowl'),('brand','Brand spots and F1'),('slack','Slack and Slackbot ads')]
def CAT(o):
    t=o['t']
    if o['rc']=='campaign' or 'MrBeast' in t or 'Million Dollar Puzzle' in t: return 'mrbeast'
    if 'Slack' in t or o['au']=='Slack' or 'Anthropic brings' in t or 'Bring your files' in t: return 'slack'
    return 'brand'
AIR=dict(key='Slack advertising runs on YouTube all year in waves: the Wolf & Badger customer spots from May 14, “AI Made Easy” from September 4, Slackbot spots from October 20, and a new series about the US National Weather Service from November 17–18.',
 note='Bars show the first and last day Google’s ad library shows each ad in the US; our last check was December 3, 2026. The busiest month is {busy}.',
 gantt_h='Every Salesforce ad with US air dates')
BREAK=dict(key='Four Salesforce commercials, second by second: the Super Bowl spot, the MrBeast Short, the Formula 1 spot with Daniel Ricciardo and a Slackbot ad.',ids=['Lp9OEfkWfLI','lb6vdKGFz6Y','o6vJ5LLv4q8','0RMi_OXA_L0'])
SECTIONS=[
 dict(id='campaigns',nav='Campaigns and TV',chip='Campaigns and TV',h2='Salesforce advertising campaigns, 2022–2026',
  key='Since 2022 the face of Salesforce has been Matthew McConaughey. In 2026 the company for the first time put a YouTube creator next to him, MrBeast. It is both the biggest reach of the year and the largest search demand: “mr beast salesforce commercial” is searched about 1,300 times a month, “salesforce super bowl ad” about 880 (Semrush estimates, US).',
  card='commercials',md=('commercials','| Campaign','**TV.**')),
 dict(id='sports',nav='Formula 1',chip='Sports',h2='Formula 1 and FIFA in Salesforce commercials',
  key='Salesforce’s main sports partnership is Formula 1. In the Ricciardo spot the driver says he knows how to make decisions on huge data; then the screen shows the Salesforce interface at F1, and the end card calls F1 an “agentic enterprise”.',
  card='sports',md=('sports','| Partnership','**How it is built in video.**')),
 dict(id='youtube-ads',nav='Slack ads',chip='YouTube ads',h2='Slack: the Salesforce ads on YouTube all year',
  key='Salesforce’s constant advertising on YouTube in the US is Slack advertising. All 22 analyzed ad videos are about Slack and Slackbot, and they account for 109 of the 150 US ads in the library export. None of the 30 ad videos is in the channels’ video lists: they are uploaded as unlisted.',
  card='youtube-ads',md=('youtube-ads','**How the ads are made (22 analyzed videos):**','**Rotation.**')),
]
FAQ=[
 ('What Salesforce ad aired during Super Bowl 2026?','The 30-second spot “MrBeast’s Vault”, aired during Super Bowl LX on February 8, 2026. The spot launched a live puzzle game with a $1 million prize, and Slackbot was the players’ helper. According to the customer story on the Salesforce website, more than a million people took part in the game.'),
 ('Why is MrBeast in a Salesforce ad?','MrBeast’s team is a customer of Salesforce and Slack. The campaign shows how his team works in Slack: short behind-the-scenes videos on YouTube and Instagram. The biggest of them, “The 27-Day Slack Strategy”, reached 65.6M views, but it was promoted.'),
 ('Who appears in Salesforce ads besides MrBeast?','Since 2022 the face of the brand campaigns has been Matthew McConaughey: #TeamEarth (2022), “Ask More of AI” (2023–2024), the Agentforce campaigns with Woody Harrelson (2024–2025), and in August 2026 a campaign about the partnership with Anthropic. Daniel Ricciardo appears in the videos about Formula 1.'),
 ('Who makes Salesforce ads?','Per IMDb (a third-party source), the brand spots with McConaughey were directed by Dante Ariola and Noam Murro, and the creative is done by Salesforce’s in-house team. The production partner of the MrBeast campaign is Beast Studios (per DesignRush). The PR agency in the US is Method Communications.'),
 ('What is the new Salesforce commercial?','The newest ads at our last check (December 3, 2026) are Slack spots: {newest_list}.'),
 ('What advertising does Salesforce run on YouTube all the time?','Mostly Slack advertising: 30-second videos with customers (Webflow, Wolf & Badger, the US National Weather Service) and Slackbot demonstrations. Most of these videos are not published on the channels: {unl} of the {n} commercials on this page are unlisted.'),
 ('What does Salesforce do with Formula 1?','Salesforce has been a Formula 1 partner since April 2022. In the videos F1 is shown as a customer that uses Salesforce products. In 2026 there is an ad with Daniel Ricciardo and the Fan1 contest to find the biggest fan.'),
]
METHOD=[
 '**Where the ads come from.** Google Ads Transparency Center, advertiser Salesforce, Inc., US export: 150 ads on 30 videos, shown from May 14 to December 3, 2026. We add the brand spots and the MrBeast campaign videos published on Salesforce channels and on MrBeast’s channel.',
 '**What we left out.** The 15-second cut of “AI Made Easy”, philanthropy and education films, a 7-minute customer story, and {dups} shorter or duplicate versions of spots already on the page (one version per spot).',
 '**Views and dates** are from the YouTube video pages on December 9, 2026. Views of unlisted ads include views from advertising.',
 '**Descriptions and passports** come from our AI analysis of each video (Gemini). Videos without a description were not analyzed.',
 '**External facts** (IMDb, Adweek, DesignRush, Semrush) are given by source and were not rechecked by us.',
]
MORE_P='The Salesforce video marketing report covers a year of Salesforce video: 847 YouTube videos, 210 Reels, LinkedIn and YouTube ads. What Salesforce promotes, what earns views on its own and what B2B marketers can copy.'
