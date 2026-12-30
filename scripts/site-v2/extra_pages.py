"""价格页和 Founder 页：沿用 features.html 的样式和内容，换成新导航、白底。"""
import re, sys
sys.path.insert(0, "/home/claude/canvas")
import site_gen as SG
SITE = SG.SITE
F = open("/home/claude/canvas/features_old.html").read()
HEAD = F[:F.find("</head>")]
HEAD = re.sub(r"<title>.*?</title>", "<title>{TITLE}</title>", HEAD, count=1, flags=re.S)
EXTRA = ('<link rel="stylesheet" href="pasero-download-2026.css?v=5">'
         '<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/lxgw-wenkai-lite-webfont@1.7.0/lxgwwenkailite-regular.css">'
         '<link rel="stylesheet" href="feed-2026.css?v=34"><link rel="stylesheet" href="pasero-white-2026.css?v=1">'
         '<style>.fd-page main{display:block}.fd-page .brand-story,.fd-page .px-pricing{background:#fff!important}'
         '.fd-pricing #pricing.px-pricing{--px-bg:#fff;--px-card:#fff;--px-card-2:#f6f8f5;--px-ink:#14241f;--px-lav:#7658b0;--px-lav-band:#f6f1fc;--px-lav-line:#d9ccef;--px-line:#e3e9e4;--px-mint:#e3f1ea;--px-mint-ink:#1f3a28;--px-muted:#56655d;color:#14241f}.fd-pricing .px-v-yes,.fd-pricing .px-plan-proai .px-plan-name{color:#16876c}.fd-pricing .px-plan-proai{border-color:#bfe0cf}@media(max-width:420px){html body>header.fd-header .navlinks{gap:12px!important}html body>header.fd-header .navlinks a:not(.btn){font-size:15px!important}}.fd-founder .story-read,.fd-founder .story-topline{display:none!important}</style></head>')


def section(start_marker, end_after=None):
    i = F.find(start_marker)
    j = F.find("</section>", F.find(end_after, i) if end_after else i) + 10
    return F[i:j]


def build(title, current, main, extra_js=""):
    s = HEAD.replace("{TITLE}", title) + EXTRA
    s += '<body class="dl-page fd-page" id="top">' + SG.header(current) + main
    s += ('<script src="pasero-ja.js?v=20261108-tools"></script><script src="pasero-i18n.js?v=20261108-tools"></script>'
          '<script src="feed-2026.js?v=10" defer></script>' + extra_js + '</body></html>')
    return s


pricing = section('<section class="px-pricing" id="pricing"')
pricing = pricing.replace('data-en="05 / PRICING" data-zh="05 / 价格方案" data-ja="05 / 料金プラン">05 / PRICING','data-en="PRICING" data-zh="价格方案" data-ja="料金プラン">PRICING')
pricing_main = '<main class="fd-pricing">' + pricing + '</main>' + SG.FOOTER

story = section('<section class="brand-story" id="story"', 'id="story-expanded"')
story = story.replace('<div class="story-expanded" id="story-expanded" hidden>', '<div class="story-expanded" id="story-expanded">')
story = re.sub(r'<div class="story-end">.*?</div>\s*</div>\s*</section>',
               lambda m: SG.FOOTER.replace('<footer class="dl-wrap">', '').replace('</footer>', '') + '</div></section>', story, flags=re.S)
founder_main = '<main class="fd-founder">' + story + '</main>'
STORY_JS = '''<script>(function(){var bs=[].slice.call(document.querySelectorAll('[data-story-lang]'));
function show(l){document.querySelectorAll('[data-story-content]').forEach(function(d){d.hidden=d.getAttribute('data-story-content')!==l});
bs.forEach(function(b){var on=b.getAttribute('data-story-lang')===l;b.classList.toggle('selected',on);b.setAttribute('aria-pressed',String(on))})}
function site(){var l=(document.documentElement.lang||'en').toLowerCase();return l.indexOf('zh')===0?'zh':l.indexOf('ja')===0?'ja':'en'}
bs.forEach(function(b){b.addEventListener('click',function(){show(b.getAttribute('data-story-lang'))})});
show(site());new MutationObserver(function(){show(site())}).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});})();</script>'''

open(SITE + "pricing.html", "w").write(build("Pricing — Pasero", "pricing", pricing_main, '<script src="pricing-2026.js?v=5"></script>'))
open(SITE + "founder.html", "w").write(build("Founder — Pasero", "founder", founder_main, STORY_JS))
print("ok")
