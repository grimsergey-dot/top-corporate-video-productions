"""Corporate video producer pages: /video-producers/ (national Top 20) and /video-producers/<city>/.

Data: studios.json (extract.py, from the published rankings) + producers.json (names and job titles
exactly as each studio lists them on its own team page; no photos, bios or contacts).
Run: python3 -I scripts/video-producers/extract.py && python3 -I scripts/video-producers/build.py
Then: python3 scripts/footer.py (menu/footer/sitemap check).
"""
import html, json, os, re, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SITE = 'https://topcorporatevideoproduction.com'
E = lambda s: html.escape(str(s if s is not None else ''), quote=True)

DATA = json.load(open(os.path.join(HERE, 'studios.json')))
PROD = json.load(open(os.path.join(HERE, 'producers.json'))) if os.path.exists(os.path.join(HERE, 'producers.json')) else {}
CHECKED = PROD.get('_checked', '')

# location config: slug, tab label, page name, coordinates (for "Producers near me")
LOCS = [
    dict(key='national', slug='', tab='National', name='the USA', lat=None, lon=None),
    dict(key='new-york', slug='new-york', tab='New York', name='New York City', short='NYC', lat=40.7128, lon=-74.006),
    dict(key='chicago', slug='chicago', tab='Chicago', name='Chicago', short='Chicago', lat=41.8781, lon=-87.6298),
    dict(key='washington-dc', slug='washington-dc', tab='Washington, DC', name='Washington, DC', short='DC', lat=38.9072, lon=-77.0369),
    dict(key='san-francisco', slug='san-francisco', tab='San Francisco', name='San Francisco', short='San Francisco', lat=37.7749, lon=-122.4194),
    dict(key='boston', slug='boston', tab='Boston', name='Boston', short='Boston', lat=42.3601, lon=-71.0589),
    dict(key='atlanta', slug='atlanta', tab='Atlanta', name='Atlanta', short='Atlanta', lat=33.749, lon=-84.388),
    dict(key='dallas', slug='dallas', tab='Dallas', name='Dallas', short='Dallas', lat=32.7767, lon=-96.797),
    dict(key='san-diego', slug='san-diego', tab='San Diego', name='San Diego', short='San Diego', lat=32.7157, lon=-117.1611),
    dict(key='las-vegas', slug='las-vegas', tab='Las Vegas', name='Las Vegas', short='Las Vegas', lat=36.1699, lon=-115.1398),
    dict(key='tampa', slug='tampa', tab='Tampa', name='Tampa', short='Tampa', lat=27.9506, lon=-82.4572),
    dict(key='cincinnati', slug='cincinnati', tab='Cincinnati', name='Cincinnati', short='Cincinnati', lat=39.1031, lon=-84.512),
    dict(key='orlando', slug='orlando', tab='Orlando', name='Orlando', short='Orlando', lat=28.5384, lon=-81.3789),
    dict(key='austin', slug='austin', tab='Austin', name='Austin', short='Austin', lat=30.2672, lon=-97.7431),
    dict(key='kansas-city', slug='kansas-city', tab='Kansas City', name='Kansas City', short='Kansas City', lat=39.0997, lon=-94.5786),
]
SEO = json.load(open(os.path.join(HERE, 'seo.json'))) if os.path.exists(os.path.join(HERE, 'seo.json')) else {}


def url_of(L):
    return '/video-producers/' + (L['slug'] + '/' if L['slug'] else '')


def people(d):
    p = PROD.get(d) or {}
    return p.get('people', []), p.get('team', '')


# Only studios that name producers on their own site are listed.
TOTAL = {k: len(v['st']) for k, v in DATA.items()}
for _k in DATA:
    DATA[_k]['st'] = [s for s in DATA[_k]['st'] if people(s['d'])[0]]

# Video examples per studio: city ranking picks first, else the national brief pool (newest first).
_CITY_BEST = {}
for _k, _v in DATA.items():
    for _s in _v['st']:
        if _s.get('best') and _s['d'] not in _CITY_BEST:
            _CITY_BEST[_s['d']] = _s['best']
_POOL = {}
for _x in json.load(open(os.path.join(ROOT, 'assets', 'brief-pool.json')))['v']:
    _em = re.sub(r'([?&])autoplay=1&?', r'\1', _x[7] or '').rstrip('?&')
    if not _em:
        continue
    _POOL.setdefault(_x[3], []).append(dict(em=_em, th=_x[6] or '', t=_x[1], c=_x[2] or '', y=_x[12] or '', u=_x[8] or ''))
for _d in _POOL:
    _POOL[_d].sort(key=lambda w: -(w['y'] or 0))
for _k in DATA:
    for _s in DATA[_k]['st']:
        if not _s.get('best'):
            _s['best'] = (_CITY_BEST.get(_s['d']) or _POOL.get(_s['d']) or [])[:5]


def shell():
    h = open(os.path.join(ROOT, 'government-video-production-companies/index.html')).read()
    head = h[:h.find('<title>')]
    hdr = h[h.find('</head>'):h.find('<nav class="crumbs"')]
    foot = re.search(r'<footer class="ftr">.*?</footer>', h, re.S).group(0)
    after = h[h.find('</footer>') + len('</footer>'):]
    css = re.search(r'site\.css\?v=(\d+)', h).group(1)
    return head, hdr, foot, after, css


HEAD, HDR, FOOT, AFTER, CSSV = shell()

CSS = '''<style>
.vph{margin-bottom:0;padding:28px 0 36px;display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:56px;align-items:end}
.vph h1{margin:18px 0 0;font-size:60px;line-height:1.05;font-weight:600}
.vph .intro{margin:22px 0 0;font-size:19px;line-height:1.6;color:#3D2C6B;max-width:700px}
.vph .cta{margin-top:28px;display:flex;gap:12px;flex-wrap:wrap}
.vpf{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.vpf div{background:#fff;border-radius:24px;padding:22px 24px}
.vpf b{display:block;font:600 40px/1.1 "Unbounded",Inter,sans-serif;color:#5B3BEB}
.vpf span{display:block;font-size:14px;color:#4A3B78;margin-top:6px}
.vpt{position:sticky;top:0;z-index:6;background:#F5F2FF;padding:14px 0;border-bottom:1px solid #CFC4FF;display:flex;align-items:center;justify-content:space-between;gap:14px}
.vpt nav{display:flex;gap:8px;flex-wrap:wrap}
.vpt nav a{display:inline-flex;align-items:center;height:44px;padding:0 18px;border-radius:999px;background:#fff;color:#1C0A45;text-decoration:none;font-size:15px;font-weight:500;box-shadow:inset 0 0 0 1px #CFC4FF;white-space:nowrap}
.vpt nav a:hover{box-shadow:inset 0 0 0 1.5px #1C0A45}
.vpt nav a[aria-current]{background:#1C0A45;color:#fff;box-shadow:none;font-weight:600}
.vpt .near{flex:none}
.vpnear{font-size:13px;color:#4A3B78;min-height:18px;margin-top:6px}
.vps{padding:44px 0 8px}
.vps-h{display:flex;align-items:baseline;justify-content:space-between;gap:24px;margin-bottom:22px}
.vps-h h2{font-size:32px;margin:0;font-weight:600}
.vps-h a{font-weight:600;font-size:15px;text-decoration:none;white-space:nowrap}
.vpl{display:flex;flex-direction:column;gap:18px}
.vpc{background:#fff;border-radius:24px;padding:26px 28px;display:grid;grid-template-columns:64px minmax(0,1fr) 320px;gap:26px;align-items:start}
.vpc .rk{width:64px;height:64px;border-radius:18px;background:#1C0A45;color:#fff;display:flex;align-items:center;justify-content:center;font:600 22px "Unbounded",Inter,sans-serif}
.vpc h3{font-size:24px;margin:0;font-weight:600}
.vpc h3 a{color:#1C0A45;text-decoration:none}.vpc h3 a:hover{color:#4B2AD8}
.vpc .top{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.vpc .chip.dk{background:#1C0A45;color:#fff}
.vpc .tg{margin:12px 0 0;font-size:15px;line-height:1.5;color:#3D2C6B}
.vpc .ph{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:#5B3BEB;font-weight:600;margin:18px 0 10px}
.vpp{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.vpp div{display:flex;align-items:center;gap:12px;background:#F5F2FF;border-radius:16px;padding:12px 14px;min-width:0}
.vpp i{width:40px;height:40px;flex:none;border-radius:999px;background:#CFC4FF;color:#1C0A45;display:flex;align-items:center;justify-content:center;font:700 14px Inter,sans-serif;font-style:normal}
.vpp b{display:block;font-size:15px;font-weight:600;overflow-wrap:anywhere}
.vpp span{display:block;font-size:13px;color:#4A3B78}
.vpp .soc{display:flex;gap:6px;margin-top:6px}
.vpp a.li{flex:none;width:28px;height:24px;border-radius:7px;background:#fff;color:#0A66C2;display:flex;align-items:center;justify-content:center;font:700 12px/1 Inter,sans-serif;text-decoration:none;box-shadow:inset 0 0 0 1px #CFC4FF}
.vpp a.li:hover{background:#0A66C2;color:#fff}
.vpc .none{font-size:14px;color:#4A3B78;margin:0}
.vpc .acts{display:flex;align-items:center;gap:14px;margin-top:18px;flex-wrap:wrap}
.vpc .acts .lnk{font-size:14px;font-weight:600}
.vpc .vpw{grid-column:1/-1}
.vpc .vpw .crw{grid-column:auto!important;grid-row:auto!important}
.vpc .vpw .dpanel-in{padding:0}
.vpc .vpw.open .dpanel-in{padding:6px 0 4px}
.crwg{grid-template-columns:repeat(5,minmax(0,1fr))}
.crw{padding:0!important;overflow:hidden;cursor:pointer;display:flex;flex-direction:column;text-decoration:none;color:#F5F2FF}
.crw .th{position:relative;aspect-ratio:16/9;background:#2B1478}
.crw .th img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.crw .th i{position:absolute;left:50%;top:50%;width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;background:rgba(245,242,255,.92);display:flex;align-items:center;justify-content:center}
.crw .tx{padding:14px 16px 18px}
.crw .tt{font-weight:600;font-size:14px;line-height:1.35}
.crw .tc{font-size:12.5px;color:#CFC4FF;margin-top:6px}
.crw:hover .th img{transform:scale(1.03);transition:transform .5s}
.vpc .reel{position:relative;display:block;width:100%;aspect-ratio:16/9;border-radius:18px;overflow:hidden;background:#2B1478}
.vpc .reel img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .5s ease}
.vpc .reel:hover img{transform:scale(1.04)}
.vpc .reel .pl{position:absolute;left:50%;top:50%;width:52px;height:52px;margin:-26px 0 0 -26px;border-radius:999px;background:#fff;display:flex;align-items:center;justify-content:center}
.vpc .reel .rt{position:absolute;left:12px;bottom:10px;right:12px;color:#fff;font-size:12px;font-weight:600;text-shadow:0 1px 8px rgba(0,0,0,.5)}
.vpnote{font-size:13px;color:#4A3B78;margin:22px 0 0;line-height:1.55}
.vpcity{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.vpcity a{background:#fff;border-radius:24px;padding:24px 26px;text-decoration:none;color:#1C0A45;display:flex;flex-direction:column;gap:8px}
.vpcity a:hover{box-shadow:inset 0 0 0 1.5px #1C0A45}
.vpcity b{font:600 22px "Unbounded",Inter,sans-serif}
.vpcity span{font-size:14px;color:#4A3B78}
.vpcity em{font-style:normal;font-size:14px;font-weight:600;color:#4B2AD8}
.vpfaq{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.3fr);gap:40px;padding-top:64px}
.vpfaq h2{font-size:32px;margin:0 0 16px;font-weight:600}
.vpfaq details{background:#fff;border-radius:18px;margin-bottom:10px}
.vpfaq summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:16px;align-items:center;padding:18px 22px;font-weight:600;font-size:16px}
.vpfaq summary::-webkit-details-marker{display:none}
.vpfaq summary::after{content:"+";color:#5B3BEB;font-size:22px;font-weight:400}
.vpfaq details[open] summary::after{content:"−"}
.vpfaq details p{margin:0;padding:0 22px 20px;font-size:15px;line-height:1.6;color:#2A1A5E}
.vpcta{margin:72px 0 80px;background:#1C0A45;color:#fff;border-radius:28px;padding:44px 48px;display:flex;align-items:center;justify-content:space-between;gap:32px;flex-wrap:wrap}
.vpcta h2{font-size:30px;margin:0 0 12px;font-weight:600}
.vpcta p{margin:0;font-size:17px;line-height:1.5;color:#E3DBFF;max-width:720px}
.vpcta .btn{background:#fff;color:#1C0A45}
@media (max-width:1100px){.crwg{grid-template-columns:repeat(3,minmax(0,1fr))}.vph{grid-template-columns:1fr;gap:28px}.vpc{grid-template-columns:56px minmax(0,1fr)}.vpc .reel{grid-column:2}.vpc .rk{width:56px;height:56px;font-size:19px}.vpp{grid-template-columns:repeat(2,minmax(0,1fr))}.vpfaq{grid-template-columns:1fr}}
@media (max-width:760px){.crwg{grid-template-columns:repeat(2,minmax(0,1fr))}.crw .tx{padding:10px 12px 14px}.crw .tt{font-size:13px}.vph h1{font-size:38px}.vph .intro{font-size:17px}.vpf b{font-size:30px}.vpt{flex-direction:column;align-items:stretch}.vpt nav{flex-wrap:nowrap;overflow-x:auto;padding-bottom:4px;-webkit-overflow-scrolling:touch}.vpt .near{align-self:flex-start}.vps-h{flex-direction:column;gap:8px}.vps-h h2,.vpfaq h2{font-size:26px}.vpc{grid-template-columns:1fr;padding:20px}.vpc .reel{grid-column:1}.vpc .rk{width:48px;height:48px;font-size:17px;border-radius:14px}.vpp{grid-template-columns:1fr}.vpcity{grid-template-columns:1fr}.vpcta{padding:32px 24px}.vpcta h2{font-size:24px}}
</style>'''

PLAY = '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="#1C0A45"><path d="M7 4 L20 12 L7 20 Z"/></svg>'
PH_SVG = ('<svg aria-hidden="true" viewBox="0 0 640 360" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%">'
          '<rect width="640" height="360" fill="#1C0A45"/><path d="M0 260 C 160 200, 300 330, 640 220 L 640 360 L 0 360 Z" fill="#2E1677"/>'
          '<path d="M0 300 C 200 250, 380 360, 640 290 L 640 360 L 0 360 Z" fill="#3E21A8"/></svg>')


def ini(n):
    parts = [p for p in re.split(r'[\s\-]+', n) if p[:1].isalpha()]
    return (parts[0][0] + (parts[-1][0] if len(parts) > 1 else '')).upper() if parts else '·'


SOC_LABEL = [('li', 'in', 'LinkedIn'), ('instagram', 'ig', 'Instagram'), ('youtube', 'yt', 'YouTube'), ('threads', '@', 'Threads'), ('x', 'x', 'X'), ('tiktok', 'tt', 'TikTok')]


def soc_urls(p):
    out = []
    for k, short, label in SOC_LABEL:
        u = p.get('li') if k == 'li' else (p.get('soc') or {}).get(k)
        if u:
            out.append((u, short, label))
    return out


def socials(p):
    links = soc_urls(p)
    if not links:
        return ''
    return '<span class="soc">' + ''.join(
        '<a class="li" href="%s" target="_blank" rel="nofollow noopener" aria-label="%s on %s (link from the studio’s site)" title="%s">%s</a>' % (E(u), E(p['n']), label, label, short)
        for u, short, label in links) + '</span>'


def card(i, S, loc_name):
    ppl, team = people(S['d'])
    chips = ''.join('<span class="chip">%s</span>' % E(c) for c in [S.get('city'), S.get('kind')] if c)
    if S.get('band'):
        chips += '<span class="chip dk">%s</span>' % E(S['band'])
    chips += '<span class="chip">Score %s/100</span>' % E(S['s'])
    if ppl:
        pp = '<div class="ph">Producers named on the studio’s site</div><div class="vpp">' + ''.join(
            '<div><i aria-hidden="true">%s</i><p style="margin:0;min-width:0"><b>%s</b><span>%s</span>%s</p></div>' % (E(ini(p['n'])), E(p['n']), E(p['t']),
            socials(p))
            for p in ppl) + '</div>'
    else:
        pp = '<div class="ph">Producers</div><p class="none">%s does not name its producers on its website. Send a brief and the studio will reply with the producer for your project.</p>' % E(S['n'])
    acts = ('<button type="button" class="btn btn-dark btn-sm" data-cr="%d:b">Send a brief</button>' % i +
            '<a class="btn btn-ghost btn-sm" href="%s" target="_blank" rel="noopener" data-studio="%s" data-place="producers">Visit site ↗</a>' % (E(S['u']), E(S['n'])))
    works = S.get('best') or []
    wid = 'w-%s' % S['d'].replace('.', '-')
    if works:
        lbl = '%d video example%s' % (len(works), '' if len(works) == 1 else 's')
        acts += ('<button type="button" class="btn btn-ghost btn-sm" data-details data-studio="%s" aria-expanded="false" aria-controls="%s" data-lbl="%s">'
                 '<span class="lbl">%s</span><svg class="chev" aria-hidden="true" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M6 9l6 6 6-6"/></svg></button>') % (E(S['n']), wid, lbl, lbl)
    if team:
        acts += '<a class="lnk" href="%s" target="_blank" rel="noopener nofollow">Team page on %s ↗</a>' % (E(team), E(S['d']))
    reel = ''
    if S.get('reel') and S['reel'].get('em'):
        r = S['reel']
        img = ('<img src="%s" alt="" loading="lazy" decoding="async" referrerpolicy="no-referrer">' % E(r['th'].replace('maxresdefault', 'hqdefault'))) if r.get('th') else PH_SVG
        lab = 'Featured work' if r.get('isreel') is False else 'Showreel'
        reel = ('<a class="reel" href="%s" target="_blank" rel="noopener nofollow" data-cr="%d:r" data-studio="%s" aria-label="Play %s %s">%s'
                '<span class="pl">%s</span><span class="rt">%s · %s</span></a>') % (E(r['em']), i, E(S['n']), E(S['n']), lab.lower(), img, PLAY, lab, E(S['n']))
    panel = ''
    if works:
        panel = '<div class="dpanel vpw" id="%s"><div class="dpanel-in crwg">' % wid + ''.join(
            ('<a class="pcard crw" href="%s" target="_blank" rel="noopener nofollow" data-cr="%d:%d" data-studio="%s"><div class="th">%s<i>%s</i></div>'
             '<div class="tx"><div class="tt">%s</div><div class="tc">%s</div></div></a>') % (
                E(w['em']), i, j, E(S['n']),
                ('<img src="%s" alt="" loading="lazy" decoding="async" referrerpolicy="no-referrer">' % E(w['th'])) if w.get('th') else '',
                PLAY, E(w['t']), E(' · '.join(str(x) for x in [w.get('c'), w.get('y')] if x)))
            for j, w in enumerate(works)) + '</div></div>'
    return ('<article class="vpc" id="%s"><div class="rk">#%s</div><div><div class="top"><h3 class="disp"><a href="%s" target="_blank" rel="noopener" data-studio="%s" data-place="name">%s</a></h3>%s</div>'
            '%s%s<div class="acts">%s</div></div>%s%s</article>') % (
        E(S['d'].replace('.', '-')), S['r'], E(S['u']), E(S['n']), E(S['n']), chips,
        ('<p class="tg">%s</p>' % E(S['tag'])) if S.get('tag') else '', pp, acts, reel, panel)


def faq_items(L):
    city = L['name'] if L['slug'] else 'the US'
    near = (('Pick your city in the bar above, or press “Producers near me” to jump to the closest city we cover. ' if not L['slug'] else
             'Every studio on this page has a real office in %s, checked on Google Maps. ' % ('Dallas or a nearby suburb' if L['key'] == 'dallas' else 'San Diego or a bordering city' if L['key'] == 'san-diego' else 'Las Vegas, North Las Vegas or Henderson' if L['key'] == 'las-vegas' else 'Hillsborough County' if L['key'] == 'tampa' else L['name'])) +
            'Each studio passed the same checks: a real office, commissioned work for organizations, a team and at least 11 finished client videos in the last three years.')
    return [
        ('What does a video producer do?',
         'A corporate video producer runs the project for a company: turns the goal into a concept and script, sets the budget and schedule, books the crew, locations and talent, manages the shoot and edit, and delivers the final versions. At a production company the producer is your main contact from brief to delivery.'),
        ('How much does it cost to hire a corporate video producer?',
         'Studios rarely charge for a producer alone: the producer’s time is part of the production budget. What drives the price is the scope — shoot days, crew, animation, revisions. See real studio prices on our <a href="/corporate-video-prices/">corporate video prices</a> page.'),
        ('How do I find a video producer near me?' if not L['slug'] else 'How do I find a corporate video producer in %s?' % L['name'], near),
        ('Producer, production company or freelancer: which do I need?',
         'A freelance producer suits a small shoot when you already have a crew. For a finished corporate video — script, crew, edit and versions — hire a production company: its producer comes with the team. Every studio listed here is a production company.'),
        ('What should I send a producer before the first call?',
         'The goal of the video, the audience, where it will run, the deadline and a budget range, plus two or three videos you like. Our free <a href="/video-brief-template/">video brief template</a> covers it in five minutes.'),
    ]


def page(L, all_counts):
    key = L['key']
    D = DATA[key]
    st = D['st']
    nat = not L['slug']
    n_people = sum(len(people(s['d'])[0]) for s in st)
    n_named = sum(1 for s in st if people(s['d'])[0])
    leaders = sum(1 for s in st if s.get('band') == 'Leader')
    seo = SEO.get(key, {})
    if nat:
        h1 = seo.get('h1', 'Corporate Video Producers in the USA')
        title = seo.get('title', 'Corporate Video Producers in the USA: Top 20 (2026)')
        desc = seo.get('desc', 'Find a corporate video producer: the producers named by the top 20 US video production companies, ranked on public criteria. Pick your city and send one brief.')
        intro = seo.get('intro', 'Find a corporate video producer from the 20 US studios at the top of our national ranking. Every studio was checked on the same public criteria, and the producers listed are the people each studio names on its own website. Pick your city or stay with the national list, then send one brief to the studios you choose.')
        h2 = 'National Top 20 studios and their producers'
        crumbs = '<a href="/">Ranking</a> / <span>Video producers</span>'
        facts = [(n_people, 'producers named by these studios'), (len(st), 'Top 20 studios that name their producers'), (len(LOCS), 'locations: USA + %d cities' % (len(LOCS)-1)), (0, 'paid placements')]
        how = ('/methodology/', 'How we rank →')
    else:
        h1 = seo.get('h1', 'Corporate Video Producers in %s' % L['name'])
        title = seo.get('title', 'Corporate Video Producers in %s (2026)' % L['short'])
        desc = seo.get('desc', 'Find a video producer in %s: %d producers named by %d ranked local corporate video studios. Real offices, recent client work, one brief.' % (L['name'], n_people, len(st)))
        intro = seo.get('intro', ('Find a corporate video producer in %s: %d producers at %d of the %d local production companies in our city ranking — the studios that name their producers on their own websites. Every studio passed the same checks: a real office in ' + ('the Dallas area' if key == 'dallas' else 'the San Diego area' if key == 'san-diego' else 'the Las Vegas area' if key == 'las-vegas' else 'Hillsborough County' if key == 'tampa' else 'Hamilton County or Northern Kentucky' if key == 'cincinnati' else 'the city') + ', commissioned work for organizations and at least 11 client videos in three years.') % (L['name'], n_people, len(st), TOTAL[key]))
        h2 = '%s studios and their producers' % L['name']
        crumbs = '<a href="/">Ranking</a> / <a href="/video-producers/">Video producers</a> / <span>%s</span>' % E(L['name'])
        facts = [(n_people, 'producers named by these studios'), (len(st), 'ranked %s studios that name producers' % L['short']), (TOTAL[key], 'studios in our %s ranking' % L['short']), (0, 'paid placements')]
        how = ('/city-rankings/%s/' % L['slug'], 'Full %s ranking →' % L['short'])
    url = SITE + url_of(L)
    tabs = ''.join('<a href="%s"%s>%s</a>' % (url_of(x), ' aria-current="page"' if x['key'] == key else '', E(x['tab'])) for x in LOCS)
    cards = ''.join(card(i, s, L['name']) for i, s in enumerate(st))
    others = ''.join('<a href="%s"><b>%s</b><span>%s</span><em>See producers →</em></a>' % (
        url_of(x), E('National Top 20' if not x['slug'] else x['name']),
        '%d producers at %d studios' % (all_counts[x['key']][1], all_counts[x['key']][0]))
        for x in LOCS if x['key'] != key)
    faqs = faq_items(L)
    faq = ''.join('<details><summary>%s</summary><p>%s</p></details>' % (E(q), a) for q, a in faqs)
    note = ('Producer names and job titles are shown exactly as each studio lists them on its own website%s. Social links (LinkedIn, Instagram, YouTube, Threads) appear only where the studio’s own website links them to that person. We do not publish photos, bios or contact details of people. '
            'Work at one of these studios? <a href="/feedback/">Ask us to correct or remove a listing</a>. See our <a href="/privacy/">privacy notice</a>.') % (
        (', checked ' + CHECKED) if CHECKED else '')
    body = (
        '<section class="vph"><div><span class="chip">%s</span><h1 class="disp">%s</h1><p class="intro">%s</p>'
        '<div class="cta"><a class="btn btn-dark" href="#" id="cr-top-brief">Send your brief to top producers</a><a class="btn btn-ghost" href="%s">%s</a></div></div>'
        '<div class="vpf">%s</div></section>'
        '<div class="vpt"><nav aria-label="Location">%s</nav><div class="near"><button type="button" class="btn btn-ghost btn-sm" id="vp-near">'
        '<svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="10" r="3"/><path d="M12 21s-7-6.2-7-11a7 7 0 0114 0c0 4.8-7 11-7 11z"/></svg>Producers near me</button>'
        '<div class="vpnear" id="vp-near-msg" role="status" aria-live="polite"></div></div></div>'
        '<section class="vps" aria-labelledby="vp-list"><div class="vps-h"><h2 class="disp" id="vp-list">%s</h2><a href="%s">%s</a></div><div class="vpl">%s</div><p class="vpnote">%s</p></section>'
        '<section class="vps" style="padding-top:56px"><div class="vps-h"><h2 class="disp">%s</h2></div><div class="vpcity">%s</div></section>'
        '<section class="vpfaq"><div><h2 class="disp">Questions about hiring a corporate video producer</h2><p style="font-size:16px;color:#3D2C6B;line-height:1.55;margin:0">Short answers, with links to our prices and brief guides.</p></div><div>%s</div></section>'
        '<section class="vpcta"><div><h2 class="disp">Brief several producers at once</h2><p>Describe your video once and send it to the studios you tick. You confirm by email before anything is sent; studios reply to you directly.</p></div>'
        '<a class="btn" href="#" data-cr-top="1" onclick="document.getElementById(\'cr-top-brief\').click();return false;">Write a brief</a></section>'
    ) % ('Producer directory · 2026' if nat else L['name'] + ' · 2026', E(h1), E(intro), how[0], 'How we rank' if nat else 'Full city ranking',
         ''.join('<div><b>%s</b><span>%s</span></div>' % (E(a), E(b)) for a, b in facts), tabs,
         E(h2), how[0], how[1], cards, note, 'Producers by city' if nat else 'Producers in other locations', others, faq)
    # JSON-LD
    items = [{'@type': 'ListItem', 'position': i + 1, 'item': dict({'@type': 'Organization', 'name': s['n'], 'url': s['u']},
             **({'employee': [dict({'@type': 'Person', 'name': p['n'], 'jobTitle': p['t']}, **({'sameAs': [u for u, _, _ in soc_urls(p)]} if soc_urls(p) else {})) for p in people(s['d'])[0]]} if people(s['d'])[0] else {}))}
             for i, s in enumerate(st)]
    ld = [{'@context': 'https://schema.org', '@type': 'ItemList', 'name': h1, 'url': url, 'numberOfItems': len(st), 'itemListElement': items},
          {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', a)}} for q, a in faqs]},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
              {'@type': 'ListItem', 'position': 1, 'name': 'Ranking', 'item': SITE + '/'},
              {'@type': 'ListItem', 'position': 2, 'name': 'Video producers', 'item': SITE + '/video-producers/'}] + (
              [{'@type': 'ListItem', 'position': 3, 'name': L['name'], 'item': url}] if not nat else [])}]
    jsonld = ''.join('<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False) for x in ld)
    # data for cityrank.js (pop-ups, brief form)
    crd = dict(city=('the national Top 20' if nat else L['name']), slug='producers-' + (L['slug'] or 'usa'),
               st=[dict(n=s['n'], d=s['d'], u=s['u'], r=s['r'], s=s['s'], e=s.get('e', False), reel=s.get('reel'), best=s.get('best', [])) for s in st],
               top20=DATA['new-york'].get('top20') or [], lavaRank=DATA['new-york'].get('lavaRank') or 3)
    near_js = ('<script>(function(){var L=%s;var b=document.getElementById("vp-near"),m=document.getElementById("vp-near-msg");if(!b)return;'
               'b.addEventListener("click",function(){if(!navigator.geolocation){m.textContent="Your browser does not share location. Pick a city above.";return;}'
               'm.textContent="Finding the closest city we cover…";navigator.geolocation.getCurrentPosition(function(p){var best=null,bd=1e9;'
               'L.forEach(function(c){var dx=c.lat-p.coords.latitude,dy=(c.lon-p.coords.longitude)*Math.cos(p.coords.latitude*Math.PI/180),d=Math.sqrt(dx*dx+dy*dy)*111;if(d<bd){bd=d;best=c;}});'
               'try{window.gtag&&gtag("event","producers_near_me",{city:best?best.n:"",km:Math.round(bd)});}catch(_){}'
               'if(best&&bd<150){location.href=best.u;}else{m.innerHTML="We do not cover your area with a city ranking yet — the national Top 20 work with clients across the US. "+(best?"Closest city we cover: <a href=\\""+best.u+"\\">"+best.n+"</a>.":"");}'
               '},function(){m.textContent="Location not shared. Pick a city above.";},{timeout:8000,maximumAge:600000});});})();</script>') % json.dumps(
        [dict(n=x['name'], u=url_of(x), lat=x['lat'], lon=x['lon']) for x in LOCS if x['lat']])
    ver = str(int(time.time()))
    out = (HEAD + '<title>' + E(title) + '</title>\n<meta name="description" content="' + E(desc) + '">\n<link rel="canonical" href="' + url + '">\n'
           '<meta property="og:type" content="website"><meta property="og:url" content="' + url + '"><meta property="og:title" content="' + E(title) + '">'
           '<meta property="og:description" content="' + E(desc) + '"><meta property="og:site_name" content="Top Corporate Video Productions">'
           '<meta property="og:image" content="' + SITE + '/assets/og/prices.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">\n'
           '<link rel="stylesheet" href="/assets/site.css?v=' + CSSV + '">\n' + CSS + jsonld + '\n' + HDR +
           '<nav class="crumbs" aria-label="Breadcrumb">' + crumbs + '</nav>\n' + body + '\n</div>\n' + FOOT +
           AFTER.replace('</body>', '<script>window.TCVP_BRIEF_LIVE=true;window.CR_DATA=' + json.dumps(crd, ensure_ascii=False) + ';</script>\n'
                         '<script src="/assets/cityrank.js?v=' + ver + '" defer></script>\n' + near_js + '\n</body>'))
    d = os.path.join(ROOT, 'video-producers', L['slug']) if L['slug'] else os.path.join(ROOT, 'video-producers')
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(out)
    return title, desc, n_people, n_named


if __name__ == '__main__':
    counts = {}
    for L in LOCS:
        st = DATA[L['key']]['st']
        counts[L['key']] = (len(st), sum(len(people(s['d'])[0]) for s in st))
    for L in LOCS:
        t, d, n, k = page(L, counts)
        print('%-15s %2d studios, %3d producers at %2d studios | %d/%d chars | %s' % (L['key'], len(DATA[L['key']]['st']), n, k, len(t), len(d), t))
