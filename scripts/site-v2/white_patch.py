import re, glob, os, html, sys
sys.path.insert(0, "/home/claude/canvas")
import gen, tools_gen as TG, site_gen as SG
SITE = "/home/claude/site/"
LINK = '<link rel="stylesheet" href="{p}pasero-white-2026.css?v=1">'

def icard(href):
    for name, desc, draw, bg, h, hr, tag in TG.TOOLS:
        if hr == href:
            en, ja = SG.TOOL_TEXT[href][0], SG.TOOL_TEXT[href][1]
            z = SG.ZOOM.get(href, 1)
            art = draw() if z == 1 else f'<g transform="translate(90 60) scale({z}) translate(-90 -60)">{draw()}</g>'
            return (f'<a class="tl-icard" href="{href}">' + gen.svg(art, "#ffffff", en, 180, 120, "")
                    + f'<span class="tl-tc-name" data-en="{html.escape(en)}" data-zh="{html.escape(name)}" data-ja="{html.escape(ja)}">{html.escape(en)}</span></a>')
    return ""

for f in sorted(glob.glob(SITE + "*.html") + glob.glob(SITE + "tools/*.html")):
    s = open(f).read()
    pre = "../" if "/tools/" in f else ""
    if "pasero-white-2026.css" not in s:
        s = s.replace("</head>", LINK.format(p=pre) + "</head>", 1)
    if "/tools/" in f and 'class="tl-more"' in s:
        me = os.path.basename(f)
        cards = "".join(icard(h) for _, _, _, _, _, h, _ in TG.TOOLS if h != me)
        s = re.sub(r'(<section class="tl-more"[^>]*>.*?</h2>)<div class="tl-cards">.*?</div></section>',
                   lambda m: m.group(1) + f'<div class="tl-icards">{cards}</div></section>', s, flags=re.S)
    open(f, "w").write(s)
    print(os.path.basename(f), "white" if "pasero-white" in s else "-", "icards" if "tl-icards" in s else "")
