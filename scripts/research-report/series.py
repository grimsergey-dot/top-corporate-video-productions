"""Single list of the B2B video research series. Used by scripts/footer.py (menu and
footer), scripts/research-report/hub.py (the /research/ page) and build.py (links
inside each report). To publish a report: set live=True, then run
  python3 -I scripts/research-report/hub.py && python3 scripts/footer.py
and rebuild the report pages so their "More from the series" links update."""

# key, brand, slug under /research/, what the company is, live, one-line summary (live only)
SERIES = [
    ('aws', 'AWS', 'aws-video-marketing-strategy', 'Cloud and AI', True,
     'A year of AWS video: 2,515 YouTube videos, 291 Reels, LinkedIn ads and TV commercials. What AWS pays to promote, what earns views, and what B2B marketers can copy.'),
    ('salesforce', 'Salesforce', 'salesforce-video-marketing-strategy', 'CRM and AI software', False, ''),
    ('ibm', 'IBM', 'ibm-video-marketing-strategy', 'Enterprise technology and consulting', False, ''),
    ('caterpillar', 'Caterpillar', 'caterpillar-video-marketing-strategy', 'Heavy equipment', False, ''),
    ('ups', 'UPS', 'ups-video-marketing-strategy', 'Logistics and shipping', False, ''),
    ('adp', 'ADP', 'adp-video-marketing-strategy', 'Payroll and HR software', False, ''),
    ('comcast-business', 'Comcast Business', 'comcast-business-video-marketing-strategy', 'Business connectivity', False, ''),
    ('grainger', 'Grainger', 'grainger-video-marketing-strategy', 'Industrial supply', False, ''),
    ('john-deere', 'John Deere', 'john-deere-video-marketing-strategy', 'Agricultural and construction equipment', False, ''),
    ('deloitte', 'Deloitte', 'deloitte-video-marketing-strategy', 'Professional services', False, ''),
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
