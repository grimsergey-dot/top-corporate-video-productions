import json
IMG=dict(megaphone='/_blob/d6901a0b32290b8b3e033db86380f9be',cloud='/_blob/7ab9288fcbe25967e63a1d4b33f8de2b',stopwatch='/_blob/06475dce1e142618d02b3b4641961d41',popcorn='/_blob/177f2db446d670dc0404551530096cbc',clapper='/_blob/fc3dc5043b05658c41a7923504d51410')
UB="font-family: Unbounded, system-ui, sans-serif; font-weight: 600; letter-spacing: -0.02em"
def page(title,body,w,h,bg='#F5F2FF'):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Unbounded:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap">
<style>
body{{margin:0;background:{bg}}}
a{{color:#5B3BEB;text-decoration:none}}a:hover{{color:#2B1478}}
</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''
def chip(t,dark=False):
    c='background: #2B1478; color: #E3DBFF' if dark else 'background: #EAE4FF; color: #2B1478'
    return f'<span style="display: inline-block; padding: 6px 12px; border-radius: 999px; font-size: 13px; font-weight: 500; {c}">{t}</span>'
COIN='<svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true" style="flex: none"><circle cx="7" cy="7" r="6" fill="none" stroke="currentColor" stroke-width="2"></circle><line x1="7" y1="4" x2="7" y2="10" stroke="currentColor" stroke-width="2"></line></svg>'
LEAF='<svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true" style="flex: none"><path d="M7 13V7M7 7C7 4 4.5 2.5 1.5 2.5 1.5 5.5 4 7 7 7ZM7 9c0-2.5 2-4 5.5-4C12.500 8 10 9 7 9Z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"></path></svg>'
def pp(t): return f'<span style="display: inline-flex; align-items: center; gap: 6px; padding: 1px 10px; border-radius: 8px; background: #5B3BEB; color: #FFFFFF; font-weight: 600; white-space: nowrap">{COIN}{t}</span>'
def po(t): return f'<span style="display: inline-flex; align-items: center; gap: 6px; padding: 1px 10px; border-radius: 8px; background: #B9A9FF; color: #1C0A45; font-weight: 600; white-space: nowrap">{LEAF}{t}</span>'
def pn(t): return f'<span style="padding: 1px 10px; border-radius: 8px; background: #E3DBFF; color: #1C0A45; font-weight: 600; white-space: nowrap">{t}</span>'
LEGEND=f'<span style="display: inline-flex; flex-wrap: wrap; gap: 8px; font-size: 14px">{pp("Promoted")}{po("Organic")}</span>'

# ---------- 1 HERO
def stat(n,l,kind):
    tag=pp('Promoted') if kind=='p' else po('Organic')
    col='#5B3BEB' if kind=='p' else '#1C0A45'
    return f'''<div style="flex: 1 1 240px; box-sizing: border-box; padding: 24px 24px 24px 0; display: flex; flex-direction: column; gap: 10px; border-right: 1px solid #CFC4FF">
<div style="font-size: 13px">{tag}</div>
<div style="{UB}; font-size: 44px; line-height: 1.05; color: {col}">{n}</div>
<div style="font-size: 14px; line-height: 1.5; color: #3D2C6B">{l}</div>
</div>'''
nav=''.join(f'<a href="{h}" style="padding: 12px 16px; border-radius: 999px; font-size: 14px; font-weight: 600; {s}">{t}</a>' for t,h,s in [
('Summary','#top','background: #1C0A45; color: #FFFFFF'),('Platforms','Platforms.dc.html','background: #EAE4FF; color: #2B1478'),('Paid vs organic','Chart.dc.html','background: #EAE4FF; color: #2B1478'),('Creative and storyboards','Storyboard.dc.html','background: #EAE4FF; color: #2B1478'),('Video examples','#top','background: #EAE4FF; color: #2B1478'),('What to borrow','#top','background: #EAE4FF; color: #2B1478'),('FAQ','#top','background: #EAE4FF; color: #2B1478'),('Methodology','#top','background: #EAE4FF; color: #2B1478')])
main=f'''<div id="top" style="background: #F5F2FF; color: #1C0A45; font-family: Inter, system-ui, sans-serif; box-sizing: border-box; padding: 0 0 48px">
<header style="display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 16px; padding: 18px 48px">
<div style="{UB}; font-size: 13px; line-height: 1.15">Top Corporate<br>Video Productions</div>
<nav aria-label="Site" style="display: flex; flex-wrap: wrap; align-items: center; gap: 28px; font-size: 14px; font-weight: 500">
<a href="#top" style="color: #1C0A45">Top 20</a><a href="#top" style="color: #1C0A45">Industries</a><a href="#top" style="color: #1C0A45">Video types</a><a href="#top" style="color: #5B3BEB; font-weight: 600">Research</a><a href="#top" style="padding: 12px 20px; border-radius: 999px; background: #1C0A45; color: #FFFFFF; font-weight: 600">Methodology</a>
</nav>
</header>
<section style="display: flex; flex-wrap: wrap; gap: 40px; padding: 40px 48px 48px; align-items: center">
<div style="flex: 1 1 460px; min-width: 0; display: flex; flex-direction: column; gap: 24px">
<div style="display: flex; flex-wrap: wrap; gap: 8px">{chip('B2B video research · 01 of 10')}{chip('Data: Dec 2025 – Dec 2026')}</div>
<h1 style="margin: 0; {UB}; font-size: 46px; line-height: 1.08">AWS Video Marketing Strategy: the ads, the commercials and what earns views</h1>
<p style="margin: 0; font-size: 19px; line-height: 1.55; color: #3D2C6B; max-width: 540px">AWS publishes about 2,500 YouTube videos and nearly 300 Reels a year, runs a global TV campaign and works with five sports leagues. Most of the reach is bought. The organic audience comes from teaching.</p>
<div style="display: flex; flex-wrap: wrap; gap: 12px">
<a href="#summary" style="padding: 15px 24px; border-radius: 999px; background: #1C0A45; color: #FFFFFF; font-size: 15px; font-weight: 600">Read the summary</a>
<a href="Storyboard.dc.html" style="padding: 14px 24px; border-radius: 999px; border: 1px solid #1C0A45; color: #1C0A45; font-size: 15px; font-weight: 600">See the storyboards</a>
</div>
</div>
<figure style="flex: 1 1 560px; min-width: 0; margin: 0; display: flex; flex-direction: column; gap: 20px">
<div style="position: relative; height: 380px">
<div style="position: absolute; left: 0; right: 0; top: 56px; text-align: center; font-family: Unbounded, system-ui, sans-serif; font-weight: 700; letter-spacing: -0.05em; font-size: clamp(140px, 17.5vw, 240px); line-height: 1; color: #1C0A45">89%</div>
<img src="{IMG['megaphone']}" alt="" style="position: absolute; left: -8px; top: 150px; width: 236px; height: auto">
<img src="{IMG['cloud']}" alt="" style="position: absolute; right: 0; top: 0; width: 150px; height: auto">
</div>
<div role="img" aria-label="89 percent of views from promoted videos, 11 percent organic" style="display: flex; height: 18px; border-radius: 999px; overflow: hidden; border: 2px solid #1C0A45"><div style="width: 89%; background: #5B3BEB"></div><div style="width: 11%; background: #B9A9FF; border-left: 2px solid #1C0A45"></div></div>
<figcaption style="font-size: 18px; line-height: 1.75; color: #1C0A45">On YouTube, {pp('36 promoted videos')} bring <strong>89% of all views</strong>. The other {po('2,479 organic videos')} share the remaining 11%.</figcaption>
</figure>
</section>
<section id="summary" aria-label="Summary" style="margin: 0 48px; display: flex; flex-wrap: wrap; column-gap: 24px; border-top: 2px solid #1C0A45; border-bottom: 1px solid #CFC4FF">
{stat('97%','of Instagram views come from 148 promoted Reels out of 291','p')}
{stat('0.6–0.95M','views is where nearly every promoted series episode lands','p')}
{stat('870','median organic views on the main channel, with 852K subscribers','o')}
{stat('3,321','median views on the developer channel: tutorials earn the best organic','o')}
</section>
<nav aria-label="Report sections" style="display: flex; flex-wrap: wrap; gap: 8px; padding: 28px 48px 0">{nav}</nav>
</div>'''
open('Main.dc.html','w').write(page('Hero and summary',main,1360,1080))

# ---------- 2 PLATFORMS
HATCH="background-image: repeating-linear-gradient(45deg, #B9A9FF 0 2px, transparent 2px 7px);"
def screen(w,h,paid=None,extra='',dashed=False,radius=6):
    b="2px dashed #7A6BA8" if dashed else "2px solid #1C0A45"
    inner='';bg=''
    if paid is not None: inner=f'<div style="position: absolute; left: 0; right: 0; bottom: 0; height: {paid}%; background: #5B3BEB"></div><div style="position: absolute; left: 0; right: 0; top: 0; height: {100-paid}%; background: #B9A9FF; border-bottom: 2px solid #1C0A45"></div>'
    elif not dashed: bg=HATCH
    return f'<div aria-hidden="true" style="position: relative; flex: none; width: {w}px; height: {h}px; box-sizing: border-box; border: {b}; border-radius: {radius}px; overflow: hidden; background-color: #FFFFFF; {bg}">{inner}{extra}</div>'
def badge(path): return f'<span aria-hidden="true" style="flex: none; width: 40px; height: 40px; border-radius: 12px; background: #5B3BEB; display: flex; align-items: center; justify-content: center"><svg width="22" height="22" viewBox="0 0 22 22" fill="none" stroke="#FFFFFF" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">{path}</svg></span>'
IC=dict(yt='<rect x="2" y="5" width="18" height="12" rx="3"></rect><path d="M9 8.500v5l5-2.500z" fill="#FFFFFF"></path>',ig='<rect x="3" y="3" width="16" height="16" rx="5"></rect><circle cx="11" cy="11" r="3.5"></circle>',li='<rect x="3" y="7" width="16" height="11" rx="2"></rect><path d="M8 7V5h6v2M3 12h16"></path>',web='<rect x="2" y="4" width="18" height="14" rx="2"></rect><path d="M2 8h18"></path>',tv='<rect x="2" y="4" width="18" height="12" rx="2"></rect><path d="M7 19h8"></path>',sp='<path d="M6 3h10v5a5 5 0 0 1-10 0zM11 13v4M7 19h8M6 5H3c0 3 1 4 3 4M16 5h3c0 3-1 4-3 4"></path>',tw='<path d="M4 3h14v10l-4 4h-4l-3 2v-2H4z"></path><path d="M10 7v4M14 7v4"></path>',tt='<path d="M9 14a3 3 0 1 1-3-3M9 14V3h3c0 2.500 1.500 4 4 4"></path>')
tiles=[
('yt',"YouTube · 5 channels","2,515","videos a year, about 210 a month","57% are conference recordings. Organic median: 870 views on the main channel, 3,321 on the developer channel.",screen(150,84,89),"89% of views from 36 promoted videos"),
('ig',"Instagram","291","Reels a year, about 24 a month","Median 2.8M views and roughly 5.2B in total. Reach is mostly paid.",screen(48,84,97,radius=8),"97% of views from 148 promoted Reels"),
('li',"LinkedIn","121 + 122","video posts in 3.5 months, video ads in 30 days","65% of posts are video. Ads are 6-second stock-and-text clips with no voice; 87% target outside the US.",screen(84,84),"LinkedIn does not disclose views"),
('web',"Website","23 / 100","top pages carry video","A small player above the fold on product pages. Almost none on the “what is…” pages that bring the most search traffic.",screen(112,84,extra='<div style="position: absolute; left: 0; right: 0; top: 0; height: 12px; background: #1C0A45"></div><div style="position: absolute; left: 10px; top: 22px; width: 40px; height: 24px; background: #5B3BEB; border-radius: 3px"></div>'),"Player takes 3–12% of page height"),
('tv',"TV and brand","$200M+","brand budget, per an AWS job listing","“AWS is How” in 2025, “AI is how” in 2026, the AWS Quick launch in November. Real customers and sport, 10+ markets.",screen(150,84),"TV impressions not measured"),
('sp',"Sports","5","leagues","F1, NFL, NBA and WNBA, Bundesliga, PGA TOUR. The “powered by AWS” stats shown on air are the AI demo.",screen(150,84,extra='<div style="position: absolute; left: 8px; bottom: 8px; padding: 0 8px; height: 22px; background: #1C0A45; color: #FFFFFF; font-size: 11px; font-weight: 600; line-height: 22px; border-radius: 4px">Goal prob. 2%</div>'),"League broadcast reach not measured"),
('tw',"Twitch","119,784","followers","Weekly long-form shows plus re:Invent live: 80–266K views per conference stream.",screen(150,84,extra='<div style="position: absolute; right: 0; top: 0; bottom: 0; width: 40px; background: #FFFFFF; border-left: 2px solid #1C0A45"></div>'),"A view is any stream open"),
('tt',"TikTok","0","videos","The handle is reserved, the account is empty. Vertical video lives on Instagram and LinkedIn instead.",screen(48,84,dashed=True,radius=8),"Not in use"),
]
cards=''
for ic,name,num,unit,body,glyph,cap in tiles:
    cards+=f'''<article style="flex: 1 1 280px; min-width: 0; box-sizing: border-box; background: #FFFFFF; border: 1px solid #E3DBFF; border-radius: 24px; padding: 24px; display: flex; flex-direction: column; gap: 14px">
<div style="display: flex; align-items: center; gap: 12px">{badge(IC[ic])}<h3 style="margin: 0; font-size: 16px; font-weight: 700">{name}</h3></div>
<div style="display: flex; align-items: flex-end; gap: 12px; height: 84px">{glyph}<div style="font-size: 12px; line-height: 1.4; color: #4A3B78">{cap}</div></div>
<div style="display: flex; flex-direction: column; gap: 4px"><div style="{UB}; font-size: 34px; line-height: 1.1">{num}</div><div style="font-size: 13px; color: #4A3B78">{unit}</div></div>
<p style="margin: 0; font-size: 14px; line-height: 1.5; color: #3D2C6B">{body}</p>
</article>
'''
plat=f'''<div style="background: #F5F2FF; color: #1C0A45; font-family: Inter, system-ui, sans-serif; box-sizing: border-box; padding: 64px 48px 56px">
<div style="display: flex; flex-wrap: wrap; gap: 24px; align-items: flex-end; justify-content: space-between; padding-bottom: 24px; border-bottom: 2px solid #1C0A45; margin-bottom: 32px">
<div style="flex: 1 1 520px; min-width: 0; display: flex; flex-direction: column; align-items: flex-start; gap: 16px">
{chip('Platforms')}
<h2 style="margin: 0; {UB}; font-size: 46px; line-height: 1.08">Where AWS publishes video</h2>
</div>
<div style="flex: 0 1 440px; display: flex; flex-direction: column; gap: 12px; font-size: 15px; line-height: 1.55; color: #3D2C6B">
<p style="margin: 0">Each screen is drawn in the platform’s own frame. The fill shows how much of the views came from promoted videos, where that can be measured.</p>
<div style="display: flex; flex-wrap: wrap; gap: 8px; align-items: center; font-size: 14px">{pp('Promoted')}{po('Organic')}<span style="display: inline-flex; align-items: center; gap: 6px; color: #1C0A45"><span style="width: 16px; height: 16px; border: 2px solid #1C0A45; border-radius: 4px; box-sizing: border-box; {HATCH}"></span>Not measurable</span><a href="#table" style="margin-left: auto; padding: 12px 0; font-weight: 600">View as table</a></div>
</div>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 16px">
{cards}</div>
</div>'''
open('Platforms.dc.html','w').write(page('Platforms at a glance',plat,1360,1060))

# ---------- 3 CHART  (viewBox 1000x520)
pts=[(100,265.6,'1,296','Under 60 sec'),(300,348.7,'742','1–3 min'),(500,367.3,'618','3–10 min'),(700,334,'840','10–30 min'),(900,175.8,'1,895','Over 30 min')]
lab=''
for i,(x,y,v,l) in enumerate(pts):
    if i==0: pos=f'left: 17%; top: {(y-52)/5.2:.1f}%'
    elif i==4: pos=f'left: 83.500%; top: {(y-60)/5.2:.1f}%; transform: translateX(-100%)'
    else: pos=f'left: {x/10}%; top: {y/5.2:.1f}%; transform: translate(-50%, -150%)'
    lab+=f'<div style="position: absolute; {pos}; {UB}; font-size: 26px; line-height: 1; color: #1C0A45">{v}</div>\n'
    lab+=f'<div style="position: absolute; left: {x/10}%; top: 91%; transform: translateX(-50%); font-size: 14px; font-weight: 600; white-space: nowrap">{l}</div>\n'
grid=''.join(f'<div style="position: absolute; left: 0; top: {y/5.2:.1f}%; transform: translateY(-50%); font-size: 12px; color: #4A3B78; background: #FFFFFF; padding-right: 6px">{v:,}</div>\n' for v,y in ((500,385),(1000,310),(1500,235)))
def ins(n,t): return f'<div style="flex: 1 1 280px; min-width: 0; display: flex; flex-direction: column; gap: 10px"><div style="{UB}; font-size: 34px; line-height: 1.1; color: #FFFFFF">{n}</div><div style="font-size: 15px; line-height: 1.5; color: #CFC4FF">{t}</div></div>'
chart=f'''<div style="background: #F5F2FF; color: #1C0A45; font-family: Inter, system-ui, sans-serif; box-sizing: border-box; padding: 64px 48px 56px; display: flex; flex-direction: column; gap: 28px">
<div style="display: flex; flex-wrap: wrap; gap: 24px; align-items: flex-end; justify-content: space-between; padding-bottom: 24px; border-bottom: 2px solid #1C0A45">
<div style="flex: 1 1 560px; min-width: 0; display: flex; flex-direction: column; align-items: flex-start; gap: 16px">
{chip('What works without paid reach')}
<h2 style="margin: 0; {UB}; font-size: 46px; line-height: 1.08">Go short or go full-length. The middle is a valley.</h2>
</div>
<div role="group" aria-label="Channel" style="display: flex; flex-wrap: wrap; gap: 6px">
<button type="button" aria-pressed="true" style="min-height: 44px; padding: 0 18px; background: #1C0A45; color: #FFFFFF; font: 600 14px Inter, sans-serif; border: 1px solid #1C0A45; border-radius: 999px">Main channel</button>
<button type="button" aria-pressed="false" style="min-height: 44px; padding: 0 18px; background: transparent; color: #1C0A45; font: 600 14px Inter, sans-serif; border: 1px solid #1C0A45; border-radius: 999px">Events</button>
<button type="button" aria-pressed="false" style="min-height: 44px; padding: 0 18px; background: transparent; color: #1C0A45; font: 600 14px Inter, sans-serif; border: 1px solid #1C0A45; border-radius: 999px">Developers</button>
</div>
</div>
<figure style="margin: 0; background: #FFFFFF; border: 1px solid #E3DBFF; border-radius: 24px; padding: 32px; display: flex; flex-direction: column; gap: 20px">
<div style="overflow-x: auto">
<div style="position: relative; min-width: 680px; aspect-ratio: 1000 / 520">
<svg viewBox="0 0 1000 520" aria-hidden="true" style="position: absolute; inset: 0; width: 100%; height: 100%">
<rect x="400" y="150" width="400" height="310" rx="16" fill="#F5F2FF" stroke="#B9A9FF" stroke-width="2" stroke-dasharray="4 8"></rect>
<line x1="40" y1="385" x2="960" y2="385" stroke="#CFC4FF" stroke-width="2" stroke-dasharray="2 8"></line>
<line x1="40" y1="310" x2="960" y2="310" stroke="#CFC4FF" stroke-width="2" stroke-dasharray="2 8"></line>
<line x1="40" y1="235" x2="960" y2="235" stroke="#CFC4FF" stroke-width="2" stroke-dasharray="2 8"></line>
<polygon points="40,460 40,265.6 100,265.6 300,348.7 500,367.3 700,334 900,175.8 960,175.8 960,460" fill="#B9A9FF" opacity="0.55"></polygon>
<polyline points="40,265.6 100,265.6 300,348.7 500,367.3 700,334 900,175.8 960,175.8" fill="none" stroke="#5B3BEB" stroke-width="5" stroke-linejoin="round"></polyline>
<line x1="40" y1="460" x2="960" y2="460" stroke="#1C0A45" stroke-width="3"></line>
<g fill="#FFFFFF" stroke="#1C0A45" stroke-width="3"><circle cx="100" cy="265.6" r="8"></circle><circle cx="300" cy="348.7" r="8"></circle><circle cx="500" cy="367.3" r="8"></circle><circle cx="700" cy="334" r="8"></circle><circle cx="900" cy="175.8" r="8"></circle></g>
</svg>
<img src="{IMG['stopwatch']}" alt="" style="position: absolute; left: 3.500%; top: 27.500%; width: 12.500%; height: auto">
<img src="{IMG['popcorn']}" alt="" style="position: absolute; left: 84.500%; top: 2.500%; width: 10.500%; height: auto">
{grid}<div style="position: absolute; left: 60%; top: 31%; transform: translateX(-50%); padding: 6px 14px; border-radius: 999px; background: #1C0A45; color: #FFFFFF; font-size: 13px; font-weight: 600; white-space: nowrap">The valley · 3 to 30 minutes</div>
{lab}</div>
</div>
<figcaption style="display: flex; flex-direction: column; gap: 10px">
<p style="margin: 0; font-size: 18px; line-height: 1.75">Without promotion, the best performers are {pn('full recordings over 30 minutes')} at a median of 1,895 views and {pn('clips under 60 seconds')} at 1,296. Videos of {pn('3 to 10 minutes')} do worst, at 618.</p>
<p style="margin: 0; font-size: 13px; line-height: 1.5; color: #4A3B78">Median organic views by video length, AWS main YouTube channel. Promoted videos excluded (10K+ views with a like rate under 0.1%). Dec 2025 – Dec 2026.</p>
</figcaption>
</figure>
<div style="display: flex; flex-wrap: wrap; gap: 32px; background: #1C0A45; border-radius: 24px; padding: 32px">
{ins('+55–76%','more organic views for titles written as “how to”, “what is”, “tutorial” or “guide”. Main channel: 1,437 vs 816.')}
{ins('+24–40%','with AI or agents in the title, on all three channels. Main channel: 1,075 vs 767.')}
{ins('Topic beats length','on the developer channel: every length band sits between 2,674 and 3,576. These are correlations, not proven causes.')}
</div>
</div>'''
open('Chart.dc.html','w').write(page('Chart with embedded illustration',chart,1360,1300))

# ---------- 4 STORYBOARD
T=31.0;b=[0,6,9,13,18,24,28,31]
seg=''.join(f'<div style="position: absolute; left: {b[i]/T*100:.2f}%; width: calc({(b[i+1]-b[i])/T*100:.2f}% - 3px); top: 0; bottom: 0; border-radius: 6px; background: {"#5B3BEB" if 1<=i<=4 else "#1C0A45"}"></div>' for i in range(7))
ticks=''.join(f'<div style="position: absolute; left: {t/T*100:.2f}%; top: 0; font-size: 12px; font-weight: 600; color: #4A3B78">0:{t:02d}</div>' for t in b[:-1])+'<div style="position: absolute; right: 0; top: 0; font-size: 12px; font-weight: 600; color: #4A3B78">0:31</div>'
frames=[('0:00','','Locker room with kits from four sports and a neon AWS sign. The brand is on screen from the first frame.'),('0:06','2%','Bundesliga: goal probability.'),('0:09','1.89 s','Formula 1: undercut threat.'),('0:13','11%','NBA: shot difficulty.'),('0:18','34.9%','PGA TOUR: probability of making the cut.'),('0:24','','Four league logos next to AWS.'),('0:28','','Closing line: “AWS AI is how”.')]
fr=''
for tc,num,cap in frames:
    n=f'<div style="position: absolute; left: 12px; bottom: 10px; {UB}; font-size: 24px; line-height: 1; color: #FFFFFF">{num}</div>' if num else ''
    fr+=f'''<li style="flex: 1 1 150px; min-width: 0; display: flex; flex-direction: column; gap: 8px">
<div style="position: relative; aspect-ratio: 16 / 9; border-radius: 12px; overflow: hidden; background-color: #2B1478; background-image: repeating-linear-gradient(45deg, #3D2C8F 0 2px, transparent 2px 9px)"><div style="position: absolute; left: 12px; top: 10px; font-size: 10px; font-weight: 600; letter-spacing: 0.06em; color: #CFC4FF">VIDEO STILL</div>{n}</div>
<div><span style="display: inline-block; padding: 3px 10px; border-radius: 999px; background: #1C0A45; color: #FFFFFF; font-size: 13px; font-weight: 600">{tc}</span></div>
<p style="margin: 0; font-size: 13px; line-height: 1.45; color: #3D2C6B">{cap}</p>
</li>
'''
tabs=[('01','AWS is How'),('02','Sports leagues'),('03','Quick: firefighters'),('04','LinkedIn 6-sec ad'),('05','Think Quick trailer'),('06','Customer story'),('07','Explainer'),('08','Employee Reel')]
tb=''.join(f'<button type="button" aria-pressed="{"true" if n=="02" else "false"}" style="min-height: 44px; padding: 0 16px; font: 600 14px Inter, sans-serif; border-radius: 999px; border: 0; {"background: #1C0A45; color: #FFFFFF" if n=="02" else "background: #EAE4FF; color: #2B1478"}">{n} · {t}</button>\n' for n,t in tabs)
rows=[('Format','Brand spot'),('Length','31 sec'),('Cuts','12, one every 2–3 sec'),('Voice','Male narrator'),('Music','Epic'),('Brand appears','0:00, first frame'),('Call to action','None. Logo and tagline only')]
an=''.join(f'<div style="display: flex; justify-content: space-between; gap: 16px; padding: 11px 0; border-bottom: 1px solid #E3DBFF; font-size: 14px"><dt style="color: #4A3B78">{k}</dt><dd style="margin: 0; text-align: right; font-weight: 600">{v}</dd></div>\n' for k,v in rows)
story=f'''<div style="background: #F5F2FF; color: #1C0A45; font-family: Inter, system-ui, sans-serif; box-sizing: border-box; padding: 48px 48px 56px; display: flex; flex-direction: column; gap: 28px">
<div style="display: flex; flex-wrap: wrap; gap: 24px; align-items: flex-end; justify-content: space-between; padding-bottom: 20px; border-bottom: 2px solid #1C0A45">
<div style="flex: 1 1 560px; min-width: 0; display: flex; flex-direction: column; align-items: flex-start; gap: 16px">
{chip('Creative · 8 storyboards')}
<h2 style="margin: 0; {UB}; font-size: 46px; line-height: 1.08; max-width: 860px">How AWS commercials are built, frame by frame</h2>
</div>
<img src="{IMG['clapper']}" alt="" style="flex: none; width: 190px; height: auto; margin-bottom: -8px">
</div>
<div role="group" aria-label="Storyboard" style="display: flex; flex-wrap: wrap; gap: 6px">
{tb}</div>
<div style="display: flex; flex-wrap: wrap; gap: 24px; align-items: stretch">
<div style="flex: 1 1 520px; min-width: 0; display: flex; flex-direction: column; gap: 12px">
<div style="position: relative; aspect-ratio: 16 / 9; max-height: 380px; width: 100%; border-radius: 24px; overflow: hidden; background-color: #1C0A45; background-image: repeating-linear-gradient(45deg, #2B1478 0 2px, transparent 2px 9px); display: flex; align-items: center; justify-content: center">
<div style="position: absolute; left: 24px; top: 20px; font-size: 12px; font-weight: 600; letter-spacing: 0.06em; color: #CFC4FF">YOUTUBE POSTER · PLAYER LOADS ON CLICK</div>
<button type="button" aria-label="Play video: How the World’s Biggest Sports Leagues Innovate" style="width: 84px; height: 84px; border-radius: 50%; border: 0; background: #FFFFFF; display: flex; align-items: center; justify-content: center"><svg width="28" height="28" viewBox="0 0 28 28" aria-hidden="true"><polygon points="9,5 24,14 9,23" fill="#1C0A45"></polygon></svg></button>
</div>
<h3 style="margin: 0; {UB}; font-size: 20px; line-height: 1.3">AWS AI: How the World’s Biggest Sports Leagues Innovate</h3>
<div style="font-size: 14px; color: #4A3B78">YouTube · July 2026 · part of the “AI is how” campaign · a {pp('promoted')} brand spot</div>
</div>
<dl style="flex: 1 1 320px; min-width: 0; margin: 0; box-sizing: border-box; background: #FFFFFF; border: 1px solid #E3DBFF; border-radius: 24px; padding: 24px; display: flex; flex-direction: column">
<div style="{UB}; font-size: 16px; padding-bottom: 8px">Anatomy</div>
{an}</dl>
</div>
<div style="display: flex; flex-direction: column; gap: 8px">
<div style="display: flex; flex-wrap: wrap; justify-content: space-between; gap: 12px; font-size: 14px; font-weight: 600"><span>Timeline, 31 seconds</span><span style="display: flex; align-items: center; gap: 8px"><span style="width: 16px; height: 16px; border-radius: 4px; background: #5B3BEB"></span>Four proofs, about 4 seconds each</span></div>
<div aria-hidden="true" style="position: relative; height: 28px">{seg}</div>
<div aria-hidden="true" style="position: relative; height: 16px">{ticks}</div>
</div>
<ol style="list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; gap: 14px">
{fr}</ol>
<div style="display: flex; flex-wrap: wrap; gap: 24px; background: #1C0A45; color: #FFFFFF; border-radius: 24px; padding: 32px; align-items: center">
<div style="flex: 1 1 480px; min-width: 0; display: flex; flex-direction: column; align-items: flex-start; gap: 12px">{chip('The principle',True)}<p style="margin: 0; {UB}; font-size: 26px; line-height: 1.2">Four proofs, four seconds each, one number on screen per proof.</p></div>
<p style="flex: 1 1 300px; margin: 0; font-size: 15px; line-height: 1.55; color: #CFC4FF">The statistic itself is the AI demo. Borrow it: prove with customers and numbers on screen, not with promises.</p>
</div>
</div>'''
open('Storyboard.dc.html','w').write(page('Creative block with storyboard',story,1360,1400))

# ---------- 5 MOBILE
bands=[('Under 60 sec','1,296',68.4,False),('1–3 min','742',39.2,False),('3–10 min','618',32.6,True),('10–30 min','840',44.3,True),('Over 30 min','1,895',100,False)]
rows=''
for l,v,w,valley in bands:
    bg='background: #EAE4FF; ' if valley else ''
    rows+=f'''<div style="display: flex; flex-direction: column; gap: 6px; padding: 10px 12px; border-radius: 12px; {bg}">
<div style="display: flex; justify-content: space-between; align-items: baseline; gap: 8px"><span style="font-size: 14px; font-weight: 600">{l}</span><span style="{UB}; font-size: 20px; line-height: 1">{v}</span></div>
<div style="height: 14px; border-radius: 999px; background: #E3DBFF; overflow: hidden"><div style="width: {w}%; height: 100%; border-radius: 999px; background: #5B3BEB"></div></div>
</div>
'''
def ms(n,k,t):
    return f'<div style="background: #FFFFFF; border: 1px solid #E3DBFF; border-radius: 16px; padding: 14px; display: flex; flex-direction: column; gap: 6px"><div style="font-size: 12px">{pp("Promoted") if k=="p" else po("Organic")}</div><div style="{UB}; font-size: 24px; line-height: 1.1; color: {"#5B3BEB" if k=="p" else "#1C0A45"}">{n}</div><div style="font-size: 13px; line-height: 1.4; color: #3D2C6B">{t}</div></div>'
mchips=''.join(f'<a href="#m" style="flex: 0 0 auto; padding: 13px 16px; border-radius: 999px; font-size: 14px; font-weight: 600; {s}">{t}</a>' for t,s in [('Summary','background: #1C0A45; color: #FFFFFF'),('Platforms','background: #EAE4FF; color: #2B1478'),('Paid vs organic','background: #EAE4FF; color: #2B1478'),('Creative','background: #EAE4FF; color: #2B1478')])
mob=f'''<div id="m" style="width: 390px; min-height: 1800px; box-sizing: border-box; background: #F5F2FF; color: #1C0A45; font-family: Inter, system-ui, sans-serif; padding: 0 0 32px; display: flex; flex-direction: column; gap: 24px">
<header style="display: flex; justify-content: space-between; align-items: center; padding: 14px 20px"><span style="{UB}; font-size: 11px; line-height: 1.15">Top Corporate<br>Video Productions</span><a href="#m" style="padding: 12px 16px; border-radius: 999px; background: #1C0A45; color: #FFFFFF; font-size: 13px; font-weight: 600">Menu</a></header>
<div style="padding: 0 20px; display: flex; flex-direction: column; align-items: flex-start; gap: 14px">
{chip('B2B video research · 01 of 10')}
<h1 style="margin: 0; {UB}; font-size: 27px; line-height: 1.12">AWS Video Marketing Strategy: the ads, the commercials and what earns views</h1>
</div>
<figure style="margin: 0; padding: 0 20px; display: flex; flex-direction: column; gap: 14px">
<div style="position: relative; height: 190px">
<div style="position: absolute; right: 0; top: 20px; font-family: Unbounded, system-ui, sans-serif; font-weight: 700; letter-spacing: -0.05em; font-size: 112px; line-height: 1">89%</div>
<img src="{IMG['megaphone']}" alt="" style="position: absolute; left: -6px; top: 62px; width: 124px; height: auto">
</div>
<div role="img" aria-label="89 percent promoted, 11 percent organic" style="display: flex; height: 16px; border-radius: 999px; overflow: hidden; border: 2px solid #1C0A45"><div style="width: 89%; background: #5B3BEB"></div><div style="width: 11%; background: #B9A9FF; border-left: 2px solid #1C0A45"></div></div>
<figcaption style="font-size: 16px; line-height: 1.8">On YouTube, {pp('36 promoted videos')} bring <strong>89% of all views</strong>. The other {po('2,479 organic')} share 11%.</figcaption>
</figure>
<div style="margin: 0 20px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px">{ms('97%','p','of Instagram views from promoted Reels')}{ms('0.6–0.95M','p','views per promoted series episode')}{ms('870','o','median organic views, main channel')}{ms('3,321','o','median views, developer channel')}</div>
<nav aria-label="Report sections" style="display: flex; gap: 8px; overflow-x: auto; padding: 0 20px">{mchips}</nav>
<section style="margin: 0 20px; padding-top: 24px; border-top: 2px solid #1C0A45; display: flex; flex-direction: column; align-items: flex-start; gap: 14px">
{chip('What works without paid reach')}
<h2 style="margin: 0; {UB}; font-size: 23px; line-height: 1.15">Go short or go full-length. The middle is a valley.</h2>
<figure style="margin: 0; align-self: stretch; background: #FFFFFF; border: 1px solid #E3DBFF; border-radius: 20px; padding: 12px; display: flex; flex-direction: column; gap: 4px">
<div style="display: flex; justify-content: space-between; align-items: flex-end; padding: 0 8px 4px"><img src="{IMG['stopwatch']}" alt="" style="width: 64px; height: auto"><img src="{IMG['popcorn']}" alt="" style="width: 50px; height: auto"></div>
{rows}<figcaption style="padding: 10px 12px 4px; font-size: 12px; line-height: 1.5; color: #4A3B78">Median organic views by video length, AWS main YouTube channel. Shaded rows are the valley, 3 to 30 minutes. Promoted videos excluded.</figcaption>
</figure>
</section>
</div>'''
open('Mobile.dc.html','w').write(page('Phone: summary and chart',mob,390,1800))
# (concept-canvas bookkeeping removed: not needed for the page build)
import os
for f in os.listdir('.'): print(f,os.path.getsize(f))
