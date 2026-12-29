import re, glob, os, sys
sys.path.insert(0, "/home/claude/canvas")
import site_gen as SG
SITE = SG.SITE
H = SG.header()
NAV = re.search(r'<nav class="navlinks".*?</nav>', H, re.S).group(0)

def pref(html, p):
    return re.sub(r'href="(?!https?:|#|/|\.\./)([^"]+)"', lambda m: f'href="{p}{m.group(1)}"', html)

files = ["download.html", "privacy.html", "mobile.html"] + [f for f in glob.glob(SITE + "tools/*.html") if not f.endswith("index.html")]
for f in files:
    f = f if f.startswith("/") else SITE + f
    p = "../" if "/tools/" in f else ""
    s = open(f).read()
    s = re.sub(r'<nav class="navlinks".*?</nav>', lambda m: pref(NAV, p), s, count=1, flags=re.S)
    s = re.sub(r'<header(?![^>]*fd-header)', '<header class="fd-header"', s, count=1)
    if "feed-2026.css" not in s:
        s = s.replace(f'<link rel="stylesheet" href="{p}pasero-white-2026.css?v=1">',
                      f'<link rel="stylesheet" href="{p}feed-2026.css?v=3"><link rel="stylesheet" href="{p}pasero-white-2026.css?v=1">', 1)
    s = s.replace("features-v2.html", "features.html").replace("tools-v2.html", "tools.html").replace("pricing-v2.html", "pricing.html")
    s = s.replace(f'href="{p}index.html#pricing"', f'href="{p}pricing.html"').replace(f'href="{p}features.html#pricing"', f'href="{p}pricing.html"')
    open(f, "w").write(s)
    print(os.path.basename(f), "feed" if "feed-2026.css" in s else "NO FEED", s.count('class="navlinks"'))

# game page
g = open(SITE + "index.html").read().replace("features-v2.html", "features.html")
open(SITE + "index.html", "w").write(g)

# tools/index.html → the new tools page
open(SITE + "tools/index.html", "w").write(
    '<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Free lab tools — Pasero</title>'
    '<link rel="canonical" href="https://pasero.app/tools.html"><meta http-equiv="refresh" content="0; url=../tools.html">'
    '<script>location.replace("../tools.html"+location.search+location.hash)</script></head>'
    '<body><p><a href="../tools.html">Free lab tools</a></p></body></html>')
