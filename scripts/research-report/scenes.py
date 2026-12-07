import runpy, json
g=runpy.run_path(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'scenes_base.py'))
page,chip,pp,po,pn,UB,stat,nav=[g[k] for k in ('page','chip','pp','po','pn','UB','stat','nav')]
N={k:'img/'+k+'.webp' for k in ['mega2','phone2','coins2','stage','studio','steadi','crew','mega','phone','coins','runner','stadium']}
def star(l,t,s,c='#1C0A45'): return f'<svg aria-hidden="true" viewBox="0 0 20 20" style="position: absolute; left: {l}%; top: {t}%; width: {s}%; height: auto"><path d="M10 0C10.800 6 14 9.200 20 10 14 10.800 10.800 14 10 20 9.200 14 6 10.800 0 10 6 9.200 9.200 6 10 0Z" fill="{c}"></path></svg>'
BIG='position: absolute; left: 6%; top: 20.370%; font-family: Unbounded, system-ui, sans-serif; font-weight: 300; font-size: 32cqw; line-height: 1; letter-spacing: -0.02em; white-space: nowrap; color: #1C0A45'
weave=f'''<div style="position: relative; aspect-ratio: 1000 / 540; container-type: inline-size">
<div style="{BIG}">89%</div>
<img src="{N['mega2']}" alt="" style="position: absolute; left: -4.500%; top: 25%; width: 33%; height: auto">
<img src="{N['phone2']}" alt="" style="position: absolute; left: 50%; top: 15.700%; width: 19%; height: auto">
<div aria-hidden="true" style="position: absolute; inset: 0; clip-path: inset(0 67% 51.700% 0)"><div style="{BIG}">89%</div></div>
<div aria-hidden="true" style="position: absolute; inset: 0; clip-path: inset(0 0 0 57.300%)"><div style="{BIG}">89%</div></div>
<img src="{N['coins2']}" alt="" style="position: absolute; left: 76%; top: 58.300%; width: 23.500%; height: auto">
{star(34.5,12,3)}{star(46,84,2.2,'#5B3BEB')}{star(74,8,2.6,'#5B3BEB')}{star(2,14,2)}{star(96,40,2)}
</div>'''
main=f'''<div id="top" style="background: #F5F2FF; color: #1C0A45; font-family: Inter, system-ui, sans-serif; box-sizing: border-box; padding: 0 0 48px; overflow-x: hidden">
<header style="display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 16px; padding: 18px 48px">
<div style="{UB}; font-size: 13px; line-height: 1.15">Top Corporate<br>Video Productions</div>
<nav aria-label="Site" style="display: flex; flex-wrap: wrap; align-items: center; gap: 28px; font-size: 14px; font-weight: 500">
<a href="#top" style="color: #1C0A45">Top 20</a><a href="#top" style="color: #1C0A45">Industries</a><a href="#top" style="color: #1C0A45">Video types</a><a href="#top" style="color: #5B3BEB; font-weight: 600">Research</a><a href="#top" style="padding: 12px 20px; border-radius: 999px; background: #1C0A45; color: #FFFFFF; font-weight: 600">Methodology</a>
</nav>
</header>
<section style="display: flex; flex-wrap: wrap; gap: 40px; padding: 32px 48px 56px; align-items: center">
<div style="flex: 1 1 420px; min-width: 0; display: flex; flex-direction: column; gap: 24px">
<div style="display: flex; flex-wrap: wrap; gap: 8px">{chip('B2B video research · 01 of 10')}{chip('Data: Dec 2025 – Dec 2026')}</div>
<h1 style="margin: 0; {UB}; font-size: 44px; line-height: 1.08">AWS Video Marketing Strategy: the ads, the commercials and what earns views</h1>
<p style="margin: 0; font-size: 19px; line-height: 1.55; color: #3D2C6B; max-width: 520px">AWS publishes about 2,500 YouTube videos and nearly 300 Reels a year, runs a global TV campaign and works with five sports leagues. Most of the reach is bought. The organic audience comes from teaching.</p>
<div style="display: flex; flex-wrap: wrap; gap: 12px">
<a href="#summary" style="padding: 15px 24px; border-radius: 999px; background: #1C0A45; color: #FFFFFF; font-size: 15px; font-weight: 600">Read the summary</a>
<a href="Storyboard.dc.html" style="padding: 14px 24px; border-radius: 999px; border: 1px solid #1C0A45; color: #1C0A45; font-size: 15px; font-weight: 600">See the storyboards</a>
</div>
</div>
<figure style="flex: 1.25 1 600px; min-width: 0; margin: 0; display: flex; flex-direction: column; gap: 18px">
{weave}
<div role="img" aria-label="89 percent of views from promoted videos, 11 percent organic" style="display: flex; width: 74%; height: 18px; border-radius: 999px; overflow: hidden; border: 2px solid #1C0A45"><div style="width: 89%; background: #5B3BEB"></div><div style="width: 11%; background: #B9A9FF; border-left: 2px solid #1C0A45"></div></div>
<figcaption style="font-size: 18px; line-height: 1.75; color: #1C0A45; max-width: 600px">On YouTube, {pp('36 promoted videos')} bring <strong>89% of all views</strong>. The other {po('2,479 organic videos')} share the remaining 11%.</figcaption>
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
open('Main.dc.html','w').write(page('Hero and summary',main,1360,1000).replace('Unbounded:wght@500;600;700','Unbounded:wght@300;500;600;700'))

# ---------- TIMELINE + STAGE (box 1264x720)
def tick(x,l): return f'<div style="position: absolute; left: {x}%; top: 29.500%; bottom: 30%; border-left: 2px dotted #B9A9FF"></div><div style="position: absolute; left: {x}%; top: 70.800%; transform: translateX(-50%); font-size: 1cqw; font-weight: 600; color: #4A3B78; white-space: nowrap">{l}</div>'
def beam(x,y,col): return f'<div style="position: absolute; left: {x}%; width: {40.5-x}%; top: {y}%; height: 4.200%; border-radius: 999px 0 0 999px; background: linear-gradient(90deg, {col} 0%, {col} 18%, rgba(227,219,255,0.35) 100%)"></div><div aria-hidden="true" style="position: absolute; left: {x}%; top: {y+2.1}%; width: 1.700cqw; height: 1.700cqw; transform: translate(-50%, -50%) rotate(45deg); border-radius: 0.300cqw; background: {col}; border: 0.160cqw solid #1C0A45"></div>'
def call(pos,y,txt,dark=True):
    c='background: #5B3BEB; color: #FFFFFF' if dark else 'background: #B9A9FF; color: #1C0A45'
    return f'<div style="position: absolute; {pos}; top: {y}%; padding: 0.350cqw 0.900cqw; border-radius: 0.600cqw; font-size: 1.050cqw; line-height: 1.3; white-space: nowrap; {c}">{txt}</div>'
def od(n,l,k): return f'<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 0.300cqw"><div style="{UB}; font-size: 2.200cqw; line-height: 1.1; color: {"#5B3BEB" if k=="p" else "#1C0A45"}">{n}</div><div style="font-size: 1cqw; line-height: 1.35; color: #3D2C6B">{l}</div></div>'
tl=f'''<div style="background: #F5F2FF; color: #1C0A45; font-family: Inter, system-ui, sans-serif; box-sizing: border-box; padding: 56px 48px 56px">
<div style="overflow-x: auto; overflow-y: hidden; padding-bottom: 8px">
<figure style="margin: 0; position: relative; min-width: 1000px; aspect-ratio: 1264 / 720; container-type: inline-size">
<div style="position: absolute; left: 0; top: 0; width: 39%; display: flex; flex-direction: column; align-items: flex-start; gap: 0.900cqw">
<span style="display: inline-block; padding: 0.450cqw 0.950cqw; border-radius: 999px; background: #EAE4FF; color: #2B1478; font-size: 1.030cqw; font-weight: 500">Launch calendar</span>
<h2 style="margin: 0; {UB}; font-size: 2.600cqw; line-height: 1.1">Countdown to re:Invent: two weeks of paid warm-up</h2>
<p style="margin: 0; font-size: 1.250cqw; line-height: 1.5; color: #3D2C6B">AWS starts buying reach two weeks before the keynote. On conference days it posts 5–8 times more video than on a normal day.</p>
</div>
<div style="position: absolute; left: 0; right: 0; top: 27%; height: 48%; background: #FFFFFF; border: 1px solid #E3DBFF; border-radius: 24px"></div>
{tick(5.5,'2 weeks out')}{tick(14.25,'10 days out')}{tick(25.5,'6 days out')}
<div style="position: absolute; left: 3%; width: 37.500%; top: 70%; border-top: 2px solid #1C0A45"></div>
{beam(5.5,39,'#5B3BEB')}{beam(14.25,51,'#5B3BEB')}{beam(25.5,63,'#B9A9FF')}
{call('left: 5.500%',34.3,'<strong>Nov 17</strong> · 39 new YouTube ads in a day')}
{call('left: 14.250%',46.3,'<strong>Nov 20–21</strong> · 62 new LinkedIn ads')}
{call('right: 60.500%',58.3,'<strong>Nov 25</strong> · 27 event videos uploaded in a day',False)}
<div style="position: absolute; left: 39.400%; width: 3.300%; top: 31.500%; height: 41%; background: #1C0A45; border-radius: 0.900cqw; clip-path: polygon(0 8%, 50% 0, 100% 8%, 100% 92%, 50% 100%, 0 92%); display: flex; align-items: center; justify-content: center"><span style="writing-mode: vertical-rl; transform: rotate(180deg); color: #FFFFFF; font-size: 1.150cqw; font-weight: 700; white-space: nowrap">re:Invent · Dec 1</span></div>
<div style="position: absolute; left: 0; right: 0; top: 78%; height: 22%; box-sizing: border-box; background: #E3DBFF; border-radius: 24px; padding: 1.700cqw 2.400cqw"><div style="width: 36%; display: flex; flex-direction: column; align-items: flex-start; gap: 0.800cqw"><span style="{UB}; font-size: 1.250cqw">Opening day, Dec 1</span><div style="display: flex; gap: 1.200cqw; align-self: stretch">{od('+23','new YouTube ads','p')}{od('+14','new LinkedIn ads','p')}{od('18','YouTube videos','o')}{od('6','Reels','o')}{od('9','LinkedIn video posts','o')}</div></div></div>
<img src="{N['stage']}" alt="" style="position: absolute; left: 37%; top: 26.400%; width: 63%; height: auto">
{star(44,6,1.6,'#5B3BEB')}{star(96,10,1.3)}{star(36.5,24,1.1)}
</figure>
</div>
<p style="margin: 16px 0 0; font-size: 13px; line-height: 1.5; color: #4A3B78">Dates are the first day new ads or uploads appear in the YouTube and LinkedIn ad libraries and on AWS channels, Nov 17 – Dec 3, 2026. Data ends on day three of the conference.</p>
</div>'''
open('Chart.dc.html','w').write(page('Timeline with illustration',tl,1360,900))

# ---------- VALLEY on the track (box 1264x760)
W,H=1264,760; VP=(784,380); GY=418; xb=[101,329,556,784,1011,1239]
vals=[('Under 60 sec','1,327',132),('1–3 min','742',74),('3–10 min','622',62),('10–30 min','840',84),('Over 30 min','1,905',190)]
def X(xbot,y): return VP[0]+(xbot-VP[0])*(y-VP[1])/(H-VP[1])
lines=''.join(f'<line x1="{X(x,GY):.1f}" y1="{GY}" x2="{x}" y2="{H}" stroke="#7A6BA8" stroke-width="2"></line>' for x in xb)
polys='';labs=''
YT=505
for i,(l,v,L) in enumerate(vals):
    a=xb[i]+(xb[i+1]-xb[i])*0.16; b=xb[i]+(xb[i+1]-xb[i])*0.84; yb=YT+L
    polys+=f'<polygon points="{X(a,YT):.1f},{YT} {X(b,YT):.1f},{YT} {X(b,yb):.1f},{yb} {X(a,yb):.1f},{yb}" fill="{"#F5F2FF" if i in (0,4) else "#B9A9FF"}"></polygon>'
    cx=X((xb[i]+xb[i+1])/2,yb+28)
    labs+=f'<div style="position: absolute; left: {cx/W*100:.2f}%; top: {(yb+8)/H*100:.2f}%; transform: translateX(-50%); text-align: center; white-space: nowrap"><div style="{UB}; font-size: 1.900cqw; line-height: 1.1; color: #FFFFFF">{v}</div><div style="font-size: 1.050cqw; font-weight: 600; color: #CFC4FF">{l}</div></div>\n'
def sky(n,t): return f'<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 0.400cqw"><div style="{UB}; font-size: 2.200cqw; line-height: 1.1; color: #5B3BEB">{n}</div><div style="font-size: 1.080cqw; line-height: 1.4; color: #3D2C6B">{t}</div></div>'
val=f'''<div style="background: #F5F2FF; color: #1C0A45; font-family: Inter, system-ui, sans-serif; box-sizing: border-box; padding: 56px 48px 56px">
<div style="overflow-x: auto; overflow-y: hidden">
<figure style="margin: 0; position: relative; min-width: 1000px; aspect-ratio: 1264 / 760; container-type: inline-size; border-radius: 0 0 24px 24px; overflow: hidden">
<img src="{N['studio']}" alt="" style="position: absolute; left: 30%; top: 19.470%; width: 70%; height: auto">
<div style="position: absolute; left: 0; right: 0; top: 55%; bottom: 0; background: #1C0A45"></div>
<svg viewBox="0 0 1264 760" preserveAspectRatio="none" aria-hidden="true" style="position: absolute; inset: 0; width: 100%; height: 100%">{lines}{polys}</svg>
<div style="position: absolute; left: 3%; top: 4%; width: 25%; display: flex; flex-direction: column; align-items: flex-start; gap: 0.900cqw">
<span style="display: inline-block; padding: 0.450cqw 0.950cqw; border-radius: 999px; background: #EAE4FF; color: #2B1478; font-size: 1.030cqw; font-weight: 500">What works without paid reach</span>
<h2 style="margin: 0; {UB}; font-size: 2.300cqw; line-height: 1.12">Go short or go full-length. The middle loses.</h2>
<p style="margin: 0; font-size: 1.150cqw; line-height: 1.5; color: #3D2C6B">Without promotion, clips under a minute and full recordings over 30 minutes earn the most views on AWS’s main channel. Videos of 3 to 30 minutes sit in a valley.</p>
</div>
<div style="position: absolute; left: 33%; top: 4%; width: 62%; display: flex; gap: 2.500cqw">
{sky('+55–76%','more organic views for titles written as “how to”, “what is”, “tutorial” or “guide”')}
{sky('+24–40%','more with AI or agents in the title, on all three channels')}
{sky('Topic beats length','on the developer channel: every length band sits between 2,674 and 3,576')}
</div>
<div style="position: absolute; left: 62.030%; top: 57.900%; transform: translateX(-50%); padding: 0.350cqw 1cqw; border-radius: 999px; background: #5B3BEB; color: #FFFFFF; font-size: 1.050cqw; font-weight: 600; white-space: nowrap">The valley · 3 to 30 minutes</div>
<img src="{N['steadi']}" alt="" style="position: absolute; left: 39.600%; top: 38.160%; width: 12.970%; height: auto">
{labs}<div style="position: absolute; left: 3%; bottom: 3%; font-size: 1cqw; line-height: 1.4; color: #B9A9FF; max-width: 20%">Bar length is the median organic views per video, by video length</div>
</figure>
</div>
<p style="margin: 16px 0 0; font-size: 13px; line-height: 1.5; color: #4A3B78">Median organic views by video length, AWS main YouTube channel, Dec 2025 – Dec 2026. Promoted videos excluded (10K+ views with a like rate under 0.1%). These are correlations, not proven causes.</p>
</div>'''
open('Valley.dc.html','w').write(page('Chart inside a photo',val,1360,940))

# ---------- CREATIVE opener (box 1264x620) + storyboard
tb,an,seg,ticks,fr=[g[k] for k in ('tb','an','seg','ticks','fr')]
def st3(n,l): return f'<div style="display: flex; flex-direction: column; gap: 0.300cqw"><div style="{UB}; font-size: 2.400cqw; line-height: 1.1">{n}</div><div style="font-size: 1.080cqw; color: #3D2C6B">{l}</div></div>'
story=f'''<div style="background: #F5F2FF; color: #1C0A45; font-family: Inter, system-ui, sans-serif; box-sizing: border-box; padding: 48px 48px 56px; display: flex; flex-direction: column; gap: 28px">
<div style="overflow-x: auto; overflow-y: hidden">
<div style="position: relative; min-width: 1000px; aspect-ratio: 1264 / 620; container-type: inline-size; border-radius: 0 0 24px 24px; overflow: hidden">
<img src="{N['crew']}" alt="" style="position: absolute; left: 0; bottom: 0; width: 100%; height: auto">
<div style="position: absolute; left: 3%; top: 6%; width: 46%; display: flex; flex-direction: column; align-items: flex-start; gap: 1.100cqw">
<span style="display: inline-block; padding: 0.450cqw 0.950cqw; border-radius: 999px; background: #EAE4FF; color: #2B1478; font-size: 1.030cqw; font-weight: 500">Creative · 8 storyboards</span>
<h2 style="margin: 0; {UB}; font-size: 3cqw; line-height: 1.08">How AWS commercials are built, frame by frame</h2>
<p style="margin: 0; font-size: 1.350cqw; line-height: 1.5; color: #3D2C6B; max-width: 92%">We broke 212 AWS videos down shot by shot. There is no single AWS style: there are seven formats, and each one follows its own rules.</p>
<div style="display: flex; gap: 3cqw; padding-top: 0.600cqw">{st3('212','videos broken down')}{st3('7','formats')}{st3('8','reference storyboards')}</div>
</div>
</div>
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
open('Storyboard.dc.html','w').write(page('Creative block with photo and storyboard',story,1360,1860))
# geometry export for preview
json.dump(dict(lines=[[X(x,GY),GY,x,H] for x in xb],bars=[[X(xb[i]+(xb[i+1]-xb[i])*0.16,YT),X(xb[i]+(xb[i+1]-xb[i])*0.84,YT),X(xb[i]+(xb[i+1]-xb[i])*0.84,YT+L),X(xb[i]+(xb[i+1]-xb[i])*0.16,YT+L),YT+L] for i,(l,v,L) in enumerate(vals)]),open('/home/claude/work/geo.json','w'))
