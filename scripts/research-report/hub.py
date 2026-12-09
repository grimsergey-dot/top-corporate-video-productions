"""Builds /research/index.html, the hub of the B2B video research series, from
series.py. Head, header and footer come from /tools/index.html so the page matches
the site; run scripts/footer.py afterwards to refresh the menu and footer.
Run: python3 -I scripts/research-report/hub.py"""
import os, re, json, html, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
import series

E = html.escape
DOMAIN = 'https://topcorporatevideoproduction.com'
URL = DOMAIN + series.HUB
LIVE = series.live()
N = len(series.SERIES)
TITLE = 'B2B Video Marketing Research: How Top B2B Brands Use Video (2026)'
DESC = ('Brand-by-brand research into the video marketing of %d large B2B companies: '
        'what they promote with paid media, what earns organic views, how the videos are made '
        'and what smaller B2B teams can copy.') % N
H1 = 'B2B video marketing research'
INTRO = ('We take one large B2B brand at a time and analyze a year of its video: YouTube channels, '
         'YouTube ads, Instagram Reels, LinkedIn posts and ads, TV commercials and the video on its website. '
         'Every report separates what the brand pays to promote from what earns views on its own, '
         'shows how the videos are made, and ends with what a smaller B2B team can copy.')

ref = open(os.path.join(SITE, 'tools', 'index.html')).read()

# head: keep everything except page-specific title, meta and structured data
head = ref[:ref.index('</head>')]
T_OLD = re.search(r'<title>(.*?)</title>', head).group(1)
D_OLD = re.search(r'<meta name="description" content="([^"]*)"', head).group(1)
head = head.replace(T_OLD, E(TITLE, quote=False)).replace(D_OLD, E(DESC))
head = head.replace(DOMAIN + '/tools/', URL)
# breadcrumb inside the site graph
def fix_graph(m):
    g = json.loads(m.group(1))
    for node in g.get('@graph', []):
        if node.get('@type') == 'BreadcrumbList':
            node['itemListElement'] = [
                {'@type': 'ListItem', 'position': 1, 'name': 'Ranking', 'item': DOMAIN + '/'},
                {'@type': 'ListItem', 'position': 2, 'name': 'Research', 'item': URL}]
    return '<script type="application/ld+json">' + json.dumps(g, ensure_ascii=False) + '</script>'
head = re.sub(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@graph".*?)</script>', fix_graph, head, count=1)
coll = {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': TITLE, 'url': URL, 'description': DESC,
        'isPartOf': {'@id': DOMAIN + '/#website'},
        'mainEntity': {'@type': 'ItemList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': s[1] + ' video marketing strategy', 'url': DOMAIN + series.url(s[2])}
            for i, s in enumerate(LIVE)]}}
head = re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "CollectionPage".*?</script>',
              lambda m: '<script type="application/ld+json">' + json.dumps(coll, ensure_ascii=False) + '</script>', head, count=1)

top = ref[ref.index('</head>'):ref.index('<nav class="crumbs"')]
tail = ref[ref.index('</div>\n<footer'):]


def card(i, s):
    key, brand, slug, what, live, blurb = s
    num = '%02d' % (i + 1)
    if live:
        return ('<a class="tl-card" href="%s"><div class="tl-top"><h2 class="disp">%s video marketing strategy</h2>'
                '<span class="chip chip-dark">%s</span></div><p class="rs-what">%s</p><p>%s</p><span class="tl-go">Read the report →</span></a>'
                % (series.url(slug), E(brand), num, E(what), E(blurb)))
    return ('<div class="tl-card tl-soon"><div class="tl-top"><h2 class="disp">%s</h2><span class="chip">%s</span></div>'
            '<p class="rs-what">%s</p><span class="rs-soon">Coming soon</span></div>' % (E(brand), num, E(what)))


body = ('<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Ranking</a> / Research</nav>\n'
        '<div class="st-hero"><div class="chips" style="margin-bottom:18px"><span class="chip">%d brands</span>'
        '<span class="chip">%d of %d published</span><span class="chip">One method for every brand</span></div>'
        '<h1 class="disp">%s</h1><p class="intro">%s</p></div>\n'
        '<div class="tl-grid">%s</div>\n'
        '<div class="related" style="margin:80px 0 110px"><h2 class="disp">More on B2B video</h2><div class="chips">'
        '<a class="chip" href="/guides/b2b-video-marketing/">B2B video marketing guide</a>'
        '<a class="chip" href="/best-videos/b2b-videos/">Best B2B videos of 2026</a>'
        '<a class="chip" href="/industries/technology-saas/">B2B Tech &amp; SaaS studios</a>'
        '<a class="chip" href="/industries/manufacturing-industrial/">Manufacturing &amp; Industrial studios</a>'
        '<a class="chip" href="/methodology/#video-analysis">How we analyze videos</a></div></div>\n'
        % (N, len(LIVE), N, E(H1), E(INTRO), ''.join(card(i, s) for i, s in enumerate(series.SERIES))))

out = head + top + body + tail
os.makedirs(os.path.join(SITE, 'research'), exist_ok=True)
open(os.path.join(SITE, 'research', 'index.html'), 'w').write(out)
print('research/index.html', len(out), 'bytes;', len(LIVE), 'live of', N)
