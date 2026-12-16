# Research report page: template and design system

Template for the brand video-marketing reports at `/research/<slug>/` (AWS is the first). One brand = one folder in `brands/`. The layout, styles and scripts are shared.

## Build

```
python3 -I scripts/research-report/build.py scripts/research-report/brands/aws
```

Writes `research/<SLUG>/index.html`. Images live in `research/<SLUG>/img/*.webp`. Header, footer and `<head>` are taken from `video-production-rfp-template/index.html`, so the page always matches the site. Push to `main` publishes.

Local check: copy the repo to `/tmp/site`, then `python3 scripts/research-report/shot.py 1440 '.vr-ab' '.vr-vol' …` (screenshots to `/tmp/s0.jpg…`).

## Files

| File | What it holds |
|---|---|
| `build.py` | Markdown → HTML, all components, JSON-LD, page script |
| `page.css` | All `.vr-*` styles |
| `scenes.py`, `scenes_base.py` | Woven word/number, timeline with illustration, chart inside a photo |
| `shot.py` | Headless screenshots of chosen blocks |
| `brands/<brand>/content/p1…p5.md` | Report text. Never edited for design reasons |
| `brands/<brand>/data.py` | Title, hero, stats, nav, platform cards, storyboards, scene cards, key figures |
| `brands/<brand>/prep.py` | D1 export → `videos.json` (page) + `passport_<brand>.json` (popup passports) |
| `brands/<brand>/imgmeta.json` | Image sizes and blank-screen rectangles |

Brand-specific video picks (`FORMATS`, `HOOKS`, `WSEL`, `ORGANIC_ROWS`), captions and the optional blocks (`VOLUME`, `LESSONS`, `AFTER`, `TOP_AFTER`, `NOINDEX`) live in the brand's `data.py`; `build.py` holds no brand names. Salesforce (`brands/salesforce`) is the reference for a report without an About block: `TOP_AFTER=None` puts the video library and the lessons first. A new page is built with `NOINDEX=True`; after approval remove it, set `live=True` in `series.py`, run `hub.py` and `scripts/footer.py`, add the URL to `sitemap.xml`.

Scene cards can use a graded photo instead of an illustration with a screen: give the image only `w` and `h` in `imgmeta.json`. Photos come from Envato (one new browser tab per download, otherwise Chrome blocks the second file), are resized on the device, then graded with the duotone.

## New brand in five steps

1. Export analyzed videos from D1 (`b2b_videos` + `b2b_analysis`) to `<brand>_videos.json`; check every id with YouTube oEmbed; run `prep.py`.
2. Merge `passport_<brand>.json` into `assets/passport.json` (`v` object) and bump `passport.json?v=` in `assets/site.js`.
3. Translate the report into `content/p*.md` using the directives below. Text and numbers stay as in the report.
4. Fill `data.py`; generate illustrations (prompts below); write sizes to `imgmeta.json`.
5. Build, check with `shot.py`.
6. In `series.py` set `live=True` and the one-line summary for the brand, then run `python3 -I scripts/research-report/hub.py` (the `/research/` hub), `python3 scripts/footer.py` (menu «Research ▾», mobile menu and the footer column «B2B video research» on every page), add the URL to `sitemap.xml`, and rebuild the reports already published so their «More from the series» block links the new one. Push.

## Series navigation

`series.py` is the single list of the 10 brands (order, slug, status). From it: the `/research/` hub (`hub.py`), the header dropdown and footer column (`scripts/footer.py`), breadcrumbs `Ranking / Research / <Brand> video marketing strategy`, the series chip in the hero (links to the hub) and the «More from the series» block with «Next in the series» at the end of every report. Unpublished brands appear only on the hub, as «Coming soon» cards without links.

## Markdown directives

`## Title {#id}` section · `**Key takeaway.** … What to borrow: …` dark takeaway card · `::platforms` · `::scene valley|timeline|crew` · `::about-scene` (next 5 lines: question, who, why hard, short answer, who did it) · `::formats` · `::organic-examples` · `::storyboards` · `::videos` (gallery of all analyzed videos) · `::split Label|text|pct` · `::likerate` · `::faq`. A list that starts with `**2023` becomes the evolution timeline; a list that starts with `**A bold claim` becomes the hook library with videos.

## Design rules (agreed with Sergey on AWS)

**Palette and type.** Site only: page `#F5F2FF`, ink `#1C0A45`, violet `#5B3BEB`, lilacs `#B9A9FF #CFC4FF #E3DBFF #EAE4FF`, white cards with 24px radius, pills and chips. Headings Unbounded, body Inter. No brand colours of the client, no client logos as decoration.

**Text.** The report text is never rewritten or extended. Design may only pull out what is already there: key figures, the takeaway, "what to borrow". No wall of text: every section gets a picture, an infographic of its own figures, and videos.

**Pictures.**
- Subject must come from video production, from the block's content, or from the client's business. Nothing generic.
- Picture and data are one whole: the chart is drawn inside the scene or continues the illustration; the illustration overlaps neighbouring blocks; no boxed image next to a separate chart. Benchmarks: "Countdown to re:Invent", "Go short or go full-length", "How AWS commercials are built".
- Photos: cut out, large (full width of the section), one grade for the whole page (violet duotone: `#1C0A45` → `(86,66,160)` → `(190,176,240)` → `#F5F2FF`), top fades into the page. Text sits in the empty "sky", never on top of the subject.
- Icons: light, airy, white + lavender with a thin dark outline, slightly volumetric and rich in detail.
- Videos are never placed inside an illustration.

**Woven number.** Big figure in Unbounded 300 (thin), light icons. An icon never cuts a glyph: for each icon–glyph pair there is one layer order (the icon is wholly behind that glyph or wholly in front of it), and the order changes only between glyphs. Implementation: icon `<img>` over the text, then copies of the text clipped to full-height columns of whole glyphs (`clip-path: inset(0 R% 0 L%)`, boundaries in the gaps between glyphs, measured from the font) redrawn above the icon. No horizontal clip lines through a glyph. An icon may never cover a whole digit, and icons stick out beyond the word.

**Videos.**
- Every text block has its own row of videos ("Watch"), 4 per row, picked from the analyzed set.
- Each format in the anatomy table: 2–4 examples. Each hook type: 3 examples. Each row of a creative-vs-result table: 2 examples.
- Storyboards only for videos the visitor can play.
- "Video examples" section: all analyzed videos, category chips with counts, like the site's examples pages.
- Any thumbnail opens the site popup: `tcvpModal.open(embed, title, .vinfo)` + "Save to my brief" (`tcvpShortlist.button`) + Video passport from `assets/passport.json`. No inline iframes.
- Only videos that return 200 from YouTube oEmbed. Unlisted ad videos get a descriptive title and the channel label "YouTube ad, unlisted".

**Page order.** Hero (SEO H1, ~60-word lede with keywords in the first two sentences, three facts, byline with data period and update date) → About → Video examples (4 rows + "Load more videos", category chips) → What to learn (lessons as numbered cards) → the rest of the report. `TOP=['examples','lessons']` in `data.py` moves sections up. Title ≤60 characters, description ≤160.

**Order of work.** Desktop first, published to the live page (`noindex` until approved), comments from the live page, then mobile.

## Screens

Three layouts in `page.css`: desktop, tablet (`max-width:1100px`) and phone (`max-width:640px`), plus a `900px` block for the layer building, wide chart scenes and tables. On the phone: video grids go to 2 columns, category chips scroll sideways, lesson rows turn into cards with the photo on top, the layer building becomes a two-column list, chart scenes and tables scroll sideways with a hint. Check with `shotm.py 390 4 <selectors>` and `shotm.py 820 3 <selectors>` (contact sheets in `/tmp/m*.jpg`); the page must report `sw` equal to the viewport width.

## Illustration prompts

Icons: "light airy 3D-ish icon of <object>, white and soft lavender, thin dark violet outline, rich in small details, on flat grey #8A8A8A background" → cut out by distance from grey. Photos: "black-and-white photo of <scene>, subject isolated on pure white background, large empty area at the top" → flood-fill mask from the top, then the duotone. Final photos should come from Envato; generated ones are placeholders.

### Hero bar when the split is not promoted vs organic
`HERO=dict(..., plain=True, aria='…')` draws the two hero chips without the coin/leaf icons and uses `aria` for the bar label. Use it when the headline figure is a share by channel or format (IBM: 95% of YouTube views from one channel, 0 promoted videos).

### Brands that hide likes (ADP, UPS)
- `PR_LABELS=('signs of promotion','no signs of promotion')` replaces the popup wording “promoted / organic by our rule”; the brand's `prep.py` sets `pr` by its own rule (reach threshold) and adds a `Promotion` row to the passport.
- A hero number longer than three glyphs (`98.6%`): `HERO=dict(..., fs=24, top='27.8%', clip1='57%', clip2='47%')` — font size in cqw, top offset, and the two clip boundaries. Both boundaries must fall in gaps between glyphs.
- Timelines with five or more steps get `.vr-evo-5` (smaller, higher drone) so the icon never covers the last year.
- `duo.py <src dir> <slug> c1=prefix … l07=prefix` makes the duotone photos (c* 1400×840, l* 720×560) and a contact sheet in /tmp.

## Brand commercials gallery (`/commercials/<brand>/`)

A separate SEO page per brand for “<brand> commercial / ad / commercials” queries: every YouTube ad from
Google's ad library with its US air dates, a Gantt of the brand's own spots, ads on air per month,
storyboards, dealer/partner ads, brand spots on the channel, slogan, campaigns table, FAQ (FAQPage schema),
ItemList of VideoObject. Popups use the site modal with “Save to my brief” and the video passport.

    python3 -I scripts/research-report/gallery.py scripts/research-report/brands/<brand>

Brand folder needs:
- `commercials.py` — all texts (see john-deere); `{n} {unl} {dealer} {newest} …` are filled from the data.
- `ads_lib.json` — `[vid, first_seen, last_seen, creatives, dur]` per ad video, from D1:
  `SELECT substr(vid,4), substr(min(first_seen),1,10), substr(max(last_seen),1,10), count(*), max(json_extract(text,'$.dur')) FROM b2b_ads WHERE brand=? AND library='google_youtube' AND vid LIKE 'yt:%' GROUP BY vid`
- `ads_extra.json` — `watch` {vid: [views, seconds, publishDate, unlisted]} read from the YouTube watch pages
  in Chrome (fetch `/watch?v=` on youtube.com), `oe` {vid: [title, channel]} from oEmbed for ads not in the
  analysis, `dropped_401` for ads with embedding disabled.
- Ads in prep.py `DROP` and 401s are skipped; same-title versions keep the most watched.
- In `data.py` set `COMMERCIALS=(url, chip label)`: the report then links to the gallery (hero chip and gallery intro).
- Add the page to `sitemap.xml` and to the footer (`scripts/footer.py`, “Brand commercials”), then run footer.py.

### Gallery config (commercials.py), since the second batch
- Items = ad-library videos (`ads_lib.json`) + `ads_extra.json` `ids` (brand spots from the channel) + `EXTRA_IDS`;
  `SKIP` removes ids, `CHANNEL_IDS` go to their own section; same spot in 15/30-sec cuts is kept once (most viewed, or `KEEP`).
- `CATS` + `CAT(o)` (o has t, au, rc = report category, vt, unl, fs) build the filter chips.
- `AIR` (key, note, gantt_h, optional gantt filter, primary cats + legend) draws the air-date Gantt and month bars when there are 4+ library ads.
- `BREAK` takes storyboards from data.py by id. `SECTIONS`: id, nav, chip, h2, key, card (data.py CARDS key or dict), text, points,
  md (string or `('commercials','| Campaign','**Where')` = a slice of the report section, cross-references stripped), ids, auto.
- Optional: `TITLE_OVR`, `AU_OVR`, `DESC_OVR`, `HERO_BTN`, `ALL_H2`, `MORE_P`, `EXTRA_N` (extra placeholders).
- Views in cards are current (video pages on the date of `ads_extra.json`); keep hero/fact numbers in line with them.

### Small text switches (Comcast Business)
- `HERO=dict(..., cap_pre='')` removes the default “On YouTube, ” before the hero caption when the headline figure is about another platform.
- `UPDATED_LABEL`, `MODIFIED`: the date on the page and in JSON-LD (defaults: Dec 9, 2026).
- A section with `early=True` goes right after the gallery, before the air dates (use it when Semrush shows that people search for it most, e.g. the actor for Comcast Business). `md_subs=[(from,to)]` edits a slice taken from the report.
- `ads_lib.json`: an ad's first day in Google's library belongs to the ad, not to the video. Use the later of that day and the video's upload date.
- `GAL_INTRO='{n} {b} videos …'` replaces the first sentence of the gallery intro (for example, when several versions of one ad are shown or some videos were not analyzed).
