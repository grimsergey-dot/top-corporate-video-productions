"""Collect the studios shown on the producer pages from the published ranking pages.

National Top 20: index.html (cards 1-5 and rows 6-20).
Cities: city-rankings/<slug>/index.html (cards + window.CR_DATA).
Writes scripts/video-producers/studios.json. Producer names live in producers.json (filled by hand
from each studio's own team page) and are merged by build.py.
Run: python3 -I scripts/video-producers/extract.py
"""
import html, json, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(os.path.dirname(__file__), 'studios.json')
TOP20 = os.path.join(os.path.dirname(__file__), 'top20_kv.json')  # domain -> in brief KV
CITIES = [('new-york', 'New York City'), ('chicago', 'Chicago'), ('washington-dc', 'Washington, DC'),
          ('san-francisco', 'San Francisco'), ('boston', 'Boston'), ('atlanta', 'Atlanta'), ('dallas', 'Dallas'), ('san-diego', 'San Diego'), ('las-vegas', 'Las Vegas'), ('tampa', 'Tampa'), ('cincinnati', 'Cincinnati'), ('orlando', 'Orlando'), ('austin', 'Austin'), ('kansas-city', 'Kansas City')]


def U(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s or '')).strip()


def dom(u):
    m = re.match(r'https?://(?:www\.)?([^/]+)', u or '')
    return m.group(1).lower() if m else ''


def national():
    s = open(os.path.join(ROOT, 'index.html')).read()
    kv = json.load(open(TOP20)) if os.path.exists(TOP20) else {}
    out = []
    # top 5 cards
    for b in re.findall(r'<article class="feat-wrap rv">(.*?)</article>', s, re.S):
        name = U(re.search(r'data-place="name">(.*?)</a>', b).group(1))
        url = re.search(r'class="namelink" href="([^"]+)"', b).group(1)
        chips = [U(x) for x in re.findall(r'<span class="chip">(.*?)</span>', b)]
        reel = re.search(r'class="reel" href="[^"]*"[^>]*data-video="([^"]+)" data-title="([^"]*)"', b)
        img = re.search(r'class="reel"[^>]*>.*?<img src="([^"]+)"', b, re.S)
        out.append(dict(n=name, u=url, d=dom(url), r=int(U(re.search(r'feat-n disp">(\d+)', b).group(1))),
                        s=U(re.search(r'score-n disp">([\d.]+)', b).group(1)), city=chips[0] if chips else '',
                        kind=chips[1] if len(chips) > 1 else '', tag=U((re.search(r'<p class="tag">(.*?)</p>', b) or [None, ''])[1]),
                        reel=dict(em=html.unescape(reel.group(1)).replace('autoplay=1', '').rstrip('?&'), t=U(reel.group(2)),
                                  th=img.group(1) if img else '') if reel else None))
    # rows 6-20
    for b in re.findall(r'<div class="lrow rv">(.*?)</div>\s*<div class="dpanel"', s, re.S):
        name = U(re.search(r'data-place="name">(.*?)</a>', b).group(1))
        url = re.search(r'class="namelink" href="([^"]+)"', b).group(1)
        meta = U(re.search(r'<div class="meta">(.*?)</div>', b).group(1)).split(' · ')
        reel = re.search(r'data-video="([^"]+)" data-title="([^"]*)"', b)
        img = re.search(r'class="thumb"[^>]*>\s*<img src="([^"]+)"', b)
        out.append(dict(n=name, u=url, d=dom(url), r=int(re.search(r'class="n disp">(\d+)', b).group(1)),
                        s=U(re.search(r'<b>([\d.]+)</b>', b).group(1)), city=meta[0], kind=meta[1] if len(meta) > 1 else '',
                        tag=U((re.search(r'<div class="tg">(.*?)</div>', b) or [None, ''])[1]),
                        reel=dict(em=html.unescape(reel.group(1)).replace('autoplay=1', '').replace('?&', '?').rstrip('?&'),
                                  t=U(reel.group(2)), th=img.group(1) if img else '') if reel else None))
    out.sort(key=lambda x: x['r'])
    for x in out:
        x['e'] = bool(kv.get(x['d'], True))
        x['band'] = ''
    return out


def city(slug):
    s = open(os.path.join(ROOT, 'city-rankings', slug, 'index.html')).read()
    D = json.loads(re.search(r'window.CR_DATA\s*=\s*(\{.*?\});\s*</script>', s, re.S).group(1))
    bands = {}
    for bid, label in (('leaders', 'Leader'), ('strong-group', 'Strong group'), ('also-qualified', 'Also qualified')):
        i = s.find('id="%s"' % bid)
        if i < 0:
            continue
        j = min([k for k in (s.find('class="crband"', i + 10), s.find('id="scores"', i), len(s)) if k > 0])
        for n in re.findall(r'data-place="name">(.*?)</a>', s[i:j]):
            bands[U(n)] = label
    cards = {}
    for b in re.findall(r'<article class="feat-wrap rv"[^>]*>(.*?)</article>', s, re.S):
        n = U(re.search(r'data-place="name">(.*?)</a>', b).group(1))
        chips = [U(x) for x in re.findall(r'<span class="chip">(.*?)</span>', b)]
        cards[n] = dict(hood=chips[0] if chips else '', kind=chips[1] if len(chips) > 1 else '',
                        tag=U((re.search(r'<p class="tag">(.*?)</p>', b) or [None, ''])[1]))
    out = []
    for o in D['st']:
        c = cards.get(o['n'], {})
        out.append(dict(n=o['n'], u=o['u'], d=o['d'], r=o['r'], s=o['s'], e=bool(o.get('e')), city=c.get('hood', ''),
                        kind=c.get('kind', ''), tag=c.get('tag', ''), band=bands.get(o['n'], ''), reel=o.get('reel'),
                        best=o.get('best', [])))
    return dict(name=D['city'], n=len(out), top20=D.get('top20'), lavaRank=D.get('lavaRank'), st=out)


if __name__ == '__main__':
    data = {'national': dict(name='USA', st=national())}
    for slug, nm in CITIES:
        data[slug] = city(slug)
    json.dump(data, open(OUT, 'w'), ensure_ascii=False, indent=1)
    for k, v in data.items():
        print(k, len(v['st']), sum(1 for x in v['st'] if x.get('reel')), sum(1 for x in v['st'] if x.get('band')))
