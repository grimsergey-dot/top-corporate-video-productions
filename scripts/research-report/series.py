"""Single list of the B2B video research series. Used by scripts/footer.py (menu and
footer), scripts/research-report/hub.py (the /research/ page) and build.py (links
inside each report). To publish a report: set live=True, then run
  python3 -I scripts/research-report/hub.py && python3 scripts/footer.py
and rebuild the report pages so their "More from the series" links update."""

# key, brand, slug under /research/, what the company is, live, one-line summary (live only)
SERIES = [
    ('aws', 'AWS', 'aws-video-marketing-strategy', 'Cloud and AI', True,
     'A year of AWS video: 2,515 YouTube videos, 291 Reels, LinkedIn ads and TV commercials. What AWS pays to promote, what earns views, and what B2B marketers can copy.'),
    ('salesforce', 'Salesforce', 'salesforce-video-marketing-strategy', 'CRM and AI software', True,
     'A year of Salesforce video: 847 YouTube videos, 210 Reels, LinkedIn and YouTube ads. The MrBeast Super Bowl ad, Dreamforce, Slack advertising and what B2B marketers can copy.'),
    ('ibm', 'IBM', 'ibm-video-marketing-strategy', 'Enterprise technology and consulting', True,
     'A year of IBM video: 590 YouTube videos, 60 Reels, LinkedIn ads and TV campaigns. The IBM Technology channel, the Masters and Ferrari, and what B2B marketers can copy.'),
    ('adp', 'ADP', 'adp-video-marketing-strategy', 'Payroll and HR software', True,
     'A year of ADP video: 424 YouTube videos, 176 Reels, LinkedIn posts and about 200 YouTube ads. The 25th Hour commercial, #TeamADP golf and what B2B marketers can copy.'),
    ('ups', 'UPS', 'ups-video-marketing-strategy', 'Logistics and shipping', True,
     'A year of UPS video: 127 YouTube videos, 76 Reels, LinkedIn and 30 unlisted YouTube ads. The Smart Network commercial, Title Run with Fanatics and what B2B marketers can copy.'),
    ('john-deere', 'John Deere', 'john-deere-video-marketing-strategy', 'Agricultural and construction equipment', True,
     'A year of John Deere video: 142 YouTube videos, 63 Reels, LinkedIn and about 300 YouTube ads. The MLB commercial, creator hits, dealer co-op ads and what B2B marketers can copy.'),
    ('caterpillar', 'Caterpillar', 'caterpillar-video-marketing-strategy', 'Heavy equipment', False, ''),
    ('comcast-business', 'Comcast Business', 'comcast-business-video-marketing-strategy', 'Business connectivity', True,
     'A year of Comcast Business video: 15 YouTube videos, 22 Reels, LinkedIn, TV commercials with Liev Schreiber and unlisted YouTube ads. THE PLAYERS golf and what B2B marketers can copy.'),
    ('grainger', 'Grainger', 'grainger-video-marketing-strategy', 'Industrial supply', False, ''),
    ('deloitte', 'Deloitte', 'deloitte-video-marketing-strategy', 'Professional services', True,
     'A year of Deloitte video: 829 YouTube videos, 11 unlisted YouTube ads, 54 Reels and LinkedIn. The paid Marketing Beyond podcast, McLaren and the Olympics, and what B2B marketers can copy.'),
]

HUB = '/research/'


def url(slug):
    return HUB + slug + '/'


def live():
    return [s for s in SERIES if s[4]]


def nav_links():
    """(url, label) for the header dropdown and the mobile menu."""
    return [(url(s[2]), s[1] + ' video strategy') for s in live()]


def footer_links():
    return [(url(s[2]), s[1] + ' video marketing strategy') for s in live()]
