"""生成官网新功能页（推荐页 v2）和第 2 步「酶切和 PCR」详情页。输出到官网仓库根目录。"""
import html, re, sys
sys.path.insert(0, "/home/claude/canvas")
import gen
from gen import c_box, c_gel, c_seq, c_plate, c_bars, c_slide, c_plasmid, c_protocol, c_bench, LAV, MINT

SITE = "/home/claude/site/"
SRC = open(SITE + "download.html").read()
HEAD_STYLE = SRC[SRC.index("<style>"):SRC.index("</style>") + 8]          # 官网通用的导航样式
FOOTER = re.search(r"<footer.*?</footer>", SRC, re.S).group(0).replace(
    "<span>Small but mighty.</span><span>Be simple, be real, keep cool.</span>",
    '<span class="fd-motto" data-en="Small but mighty. Be simple, be real, keep cool." '
    'data-zh="打通分子生物学人的任督二脉" data-ja="Small but mighty. Be simple, be real, keep cool.">'
    'Small but mighty. Be simple, be real, keep cool.</span>')
assert "fd-motto" in FOOTER
LANG_PICKER = re.search(r'<div class="pasero-lang-picker".*?</div></div>', SRC, re.S).group(0)
ARROW_SVG = ('<svg class="pasero-arrow-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" '
             'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M5 19 19 5M9 5h10v10"/></svg>')


def t(en, zh, ja, tag="span", cls="", extra=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<{tag}{c}{extra} data-en="{html.escape(en)}" data-zh="{html.escape(zh)}" data-ja="{html.escape(ja)}">'
            f'{html.escape(en)}</{tag}>')


def header(current=""):
    def a(href, en, zh, ja, key):
        cur = ' aria-current="page"' if key == current else ""
        return f'<a href="{href}"{cur}><span data-en="{en}" data-zh="{zh}" data-ja="{ja}">{en}</span></a>'
    return ('<header class="fd-header" data-nav-revision="20261229-feed"><div class="nav">'
            '<a class="hx-brand" href="features.html" aria-label="Pasero"><img class="hx-brand-full" src="assests/pasero-wordmark.png" alt="Pasero">'
            '<img class="hx-brand-mark" src="assests/pasero-mark.png" alt="" aria-hidden="true"></a>'
            '<nav class="navlinks" aria-label="Main navigation">'
            + a("tools.html", "Tools", "工具", "ツール", "tools")
            + a("pricing.html", "Pricing", "价格", "料金", "pricing")
            + a("founder.html", "Founder", "创始人", "創業者", "founder")
            + LANG_PICKER
            + f'<a href="download.html" class="btn"><span data-en="Download" data-zh="下载" data-ja="ダウンロード">Download</span>{ARROW_SVG}</a>'
            '</nav></div></header>')


def page(title_en, desc, body, extra_js=""):
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{title_en}</title><meta name="description" content="{html.escape(desc)}">'
            + HEAD_STYLE +
            '<link rel="stylesheet" href="pasero-language.css?v=20261026-ja2"><link rel="stylesheet" href="pasero-mobile-nav-2026.css?v=4">'
            '<link rel="stylesheet" href="pasero-download-2026.css?v=5"><link rel="stylesheet" href="pasero-ux-2026.css?v=5"><link rel="stylesheet" href="pasero-hero-2026.css?v=5"><link rel="stylesheet" href="pasero-zh-type.css?v=4">'
            '<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/lxgw-wenkai-lite-webfont@1.7.0/lxgwwenkailite-regular.css"><link rel="stylesheet" href="feed-2026.css?v=35"><link rel="stylesheet" href="pasero-white-2026.css?v=1">'
            '<script src="source-tag.js?v=1"></script><script src="/site-analytics.js?v=3"></script><script defer src="/_vercel/insights/script.js"></script>'
            '</head><body class="dl-page fd-page" id="top">' + body + FOOTER +
            '<script src="pasero-ja.js?v=20261108-tools"></script><script src="pasero-i18n.js?v=20261108-tools"></script>'
            '<script src="feed-2026.js?v=10" defer></script>' + extra_js + '</body></html>')


# ---------------------------------------------------------------- 推荐页
STEPS = [
    # n, 标题, 功能名, 一句话, 封面, 底色, alt, 分类, 搜索词, 链接
    (1, ("Find materials", "找材料做实验", "材料を探す"), ("Materials library", "材料库", "材料ライブラリ"),
     ("Which box holds each plasmid, primer and cell line. Search by name.", "质粒、引物、细胞放在哪个盒子，搜名字就到", "プラスミド、プライマー、細胞がどの箱にあるか。名前で検索。"),
     c_box, LAV, ("A freezer box with one slot lit and a tube beside it", "冻存盒，一格亮着，旁边一管样品", "1 マスだけ光る凍結ボックスとチューブ"),
     "plasmid cells", "pgl3 放哪 盒子 冰箱 位置 box freezer where 箱 冷凍庫", "feature-materials.html"),
    (2, ("Run a digest or PCR", "做酶切跑PCR", "制限酵素と PCR"), ("Digest and PCR", "酶切和 PCR", "制限酵素と PCR"),
     ("Check the virtual gel first. Reaction mixes are worked out for you.", "先看虚拟胶，反应体系自动算好", "まず仮想ゲルを確認。反応液は自動で計算。"),
     c_gel, MINT, ("A gel: ladder on the left, a few bands on the right", "一块胶，左边 marker，右边几条带", "左にマーカー、右にバンドが並ぶゲル"),
     "plasmid", "pcr 酶切 引物 胶 gel digest primer master mix 制限酵素 プライマー", "feature-pcr.html"),
    (3, ("Sequencing", "做测序", "シーケンス"), ("Sanger alignment", "测序比对", "サンガー比較"),
     ("Drop in the trace file and compare it base by base with your plasmid.", "拖进测序文件，和你的质粒逐个碱基比", "波形ファイルを入れて、プラスミドと 1 塩基ずつ比較。"),
     c_seq, LAV, ("Sequencing peaks with one base boxed", "测序峰图，一个碱基被框出来", "1 塩基が囲まれたシーケンス波形"),
     "plasmid", "测序 sanger ab1 峰图 比对 sequencing シーケンス", "feature-sequencing.html"),
    (4, ("Cell experiments", "做细胞实验", "細胞実験"), ("Cell library", "细胞库", "細胞ライブラリ"),
     ("Passages and freezes are logged. Transfection mixes are worked out.", "传代、冻存有记录，转染配料算好", "継代と凍結を記録。トランスフェクションの配合も計算。"),
     c_plate, MINT, ("A 24-well plate with 6 wells selected", "24 孔板，6 个孔选中", "6 ウェルを選んだ 24 ウェルプレート"),
     "cells", "细胞 传代 冻存 转染 cell passage freeze transfection 細胞 継代", "feature-cells.html"),
    (5, ("Follow a protocol", "照着 Protocol 做", "プロトコルどおりに"), ("Protocols", "Protocol 库", "プロトコル"),
     ("Each protocol shows where its reagents are. Search public protocols too.", "用到的试剂放在哪，点一下就到；还能搜公共方案", "使う試薬の場所がすぐわかる。公開プロトコルも検索。"),
     c_protocol, LAV, ("A protocol sheet with steps ticked off and a box position", "一页 Protocol，勾掉两步，旁边一个盒子位置", "手順にチェックが付いたプロトコルと箱の位置"),
     "plasmid cells", "protocol 方案 步骤 试剂 溶液 プロトコル 手順", "feature-protocol.html"),
    (6, ("Figures and statistics", "出图做统计", "図と統計"), ("Data analysis", "数据分析", "データ解析"),
     ("Paste a table and get a figure, with the statistics written out.", "贴上表格就出图，统计方法也写好", "表を貼るだけで図に。統計手法も書き出し。"),
     c_bars, LAV, ("A bar chart with error bars and a significance star", "带误差线和显著性星号的柱状图", "エラーバーと有意差の星が付いた棒グラフ"),
     "cells figures meeting", "数据 出图 统计 qpcr 柱状图 data chart statistics データ 統計", "feature-data.html"),
    (7, ("Lab-meeting slides", "做组会ppt", "ラボミーティングのスライド"), ("Slides", "幻灯片", "スライド"),
     ("Tick a few notes for slides. Posters and journal clubs with AI, figures drawn in the same place.", "勾几条笔记排成 PPT；海报、读论文交给 AI，插图一起画", "ノートを選んでスライドに。ポスターや論文紹介は AI で、図も同じ場所で。"),
     c_slide, MINT, ("A slide with a bar chart", "一张放着柱状图的幻灯片", "棒グラフの入ったスライド"),
     "meeting", "组会 ppt 幻灯片 汇报 slides meeting スライド", "feature-slides.html"),
]


def card(n, title, feat, desc, draw, bg, alt, cats, words, href):
    tag = "a" if href else "div"
    hr = f' href="{href}"' if href else ""
    ar = {1: "4/5", 2: "1/1", 3: "4/3", 4: "5/6", 5: "1/1", 6: "4/3", 7: "4/5"}[n]
    cover = (f'<div class="fd-art" style="background:{bg};aspect-ratio:{ar}">'
             + gen.svg(draw(), bg, alt[0], style="display:block;width:100%;height:auto") + '</div>')
    cover = cover.replace(f'aria-label="{alt[0]}"', f'aria-label="{alt[0]}" data-en-label="{alt[0]}" data-zh-label="{alt[1]}" data-ja-label="{alt[2]}"')
    more = t("See details →", "看详情 →", "詳しく見る →", cls="fd-more") if href else t("Detail page coming soon", "详情页制作中", "詳細ページは準備中", cls="fd-soon")
    return (f'<{tag}{hr} class="fd-card" id="c{n}" data-cats="{cats}" data-words="{html.escape(words)}">'
            f'<span class="fd-num" aria-hidden="true">{n}</span>{cover}'
            + t(*title, tag="h3", cls="fd-title") + t(*feat, cls="fd-feat") + t(*desc, tag="p", cls="fd-desc") + more
            + f'</{tag}>')


def feed():
    ring = open("/home/claude/canvas/cover_ring.html").read()
    ring_svg = ring[ring.index("<svg"):ring.index("</svg>") + 6]
    # 12-29: "Recommended" stays here; every other tab opens that feature's picture page.
    tabs = [("feature-materials.html", ("Storage", "库存管理", "保管")), ("feature-pcr.html", ("Plasmids", "质粒", "プラスミド")),
            ("feature-cells.html", ("Cells", "细胞", "細胞")), ("feature-protocol.html", ("Protocols", "Protocol", "プロトコル")),
            ("feature-data.html", ("Data analysis", "数据分析", "データ解析")),
            ("feature-slides.html", ("Lab meetings", "组会", "ミーティング"))]
    tab_html = ('<button type="button" class="fd-tab" data-cat="all" aria-pressed="true">'
                '<span data-en="Recommended" data-zh="推荐" data-ja="おすすめ">Recommended</span></button>'
                + "".join(f'<a class="fd-tab fd-tab-link" href="{h}"><span data-en="{v[0]}" data-zh="{v[1]}" data-ja="{v[2]}">{v[0]}</span></a>' for h, v in tabs))
    cards = "".join(card(*s) for s in STEPS)
    loop = ('<a href="feature-tracking.html" class="fd-card fd-loop" id="c8" data-cats="plasmid cells" data-words="材料追踪 回到 tracking 追跡">'
            '<svg width="56" height="56" viewBox="0 0 64 64" aria-hidden="true"><path d="M12 20a24 24 0 1 1-3 20"/><path d="M10 6v15h15"/></svg>'
            '<div>' + t("Back to step 1", "回到第 1 步", "ステップ 1 へ戻る", tag="h3", cls="fd-title")
            + t("Material tracking", "材料追踪", "材料の追跡", cls="fd-feat")
            + t("Open one tube and see every experiment it went through.", "点开一管材料，看它做过哪些实验", "1 本のチューブから、使われた実験をすべて表示。", tag="p", cls="fd-desc")
            + '</div></a>')
    bench = ('<a href="feature-bench.html" class="fd-card fd-bench" id="c9" data-cats="all" data-words="实验台 语音 bench voice 音声">'
             + gen.svg(c_bench(), MINT, "A phone on the bench with a microphone", style="display:block;width:100%;height:auto;border-radius:13px 13px 0 0")
             + '<div class="fd-bench-t">' + t("Talk, hands free", "动嘴不动手", "手を使わず、声で", tag="h3", cls="fd-title")
             + t("Bench mode", "实验台模式", "ベンチモード", cls="fd-feat")
             + t("Say each step aloud and it goes into your note.", "每一步都能说一句，记进笔记", "各ステップを声で言えば、ノートに記録。", tag="p", cls="fd-desc")
             + '</div></a>')
    body = (header() + '<main class="fd-main">'
            '<div class="fd-tabs" role="group" aria-label="Filter">' + tab_html + '</div>'
            '<label class="fd-search"><span class="fd-sr" data-en="Search features" data-zh="搜索功能" data-ja="機能を検索">Search features</span>'
            '<input type="search" id="fd-q" placeholder="Where is that tube of pGL3?" data-en-ph="Where is that tube of pGL3?" '
            'data-zh-ph="那管 pGL3 放哪了" data-ja-ph="あの pGL3 はどこ？" autocomplete="off">'
            '<span class="fd-go" aria-hidden="true" data-en="Search" data-zh="搜" data-ja="検索">Search</span></label>'
            '<section class="fd-cover"><div>'
            '<h1 data-en="What is Pasero?&lt;br&gt;It’s your life in the lab" data-zh="Pasero雀角是什么？&lt;br&gt;其实是你的科研生活" '
            'data-ja="Pasero とは？&lt;br&gt;それは、あなたの研究生活">What is Pasero?<br>It’s your life in the lab</h1>'
            '<a href="#c1" class="fd-cover-btn">' + t("Take a look", "去看看", "見てみる") + '</a></div>'
            '<div class="fd-ring">' + ring_svg + '<span class="fd-sheedy" aria-hidden="true"></span></div></section>'
            '<div class="fd-grid" id="fd-grid">' + cards + loop + bench + '</div>' +
            '<p class="fd-empty" id="fd-empty" hidden data-en="Nothing matches yet. Try another word." data-zh="没找到，换个词试试。" '
            'data-ja="見つかりません。別の言葉で試してください。">Nothing matches yet. Try another word.</p>'
            '</main>')
    return page("Features — Pasero", "Pasero features, one step of the research loop at a time.", body)


# ---------------------------------------------------------------- 详情页：酶切和 PCR
SHOT = "assests/shots/"
GALLERY = [  # slot, 描述
    ("m-plasmid-pcr", ("PCR planner on the phone: template, primers and product size", "手机上的 PCR：模板、引物和产物大小", "スマホの PCR：テンプレート、プライマー、産物サイズ")),
    ("d-notes-digest", ("Digest in a note: cut sites and the virtual gel", "笔记里的酶切：切点和虚拟胶", "ノート内の制限酵素：切断部位と仮想ゲル")),
    ("d-plasmid-primer", ("Primers on the plasmid sequence, with Tm", "引物标在质粒序列上，带 Tm", "プラスミド配列上のプライマーと Tm")),
    ("m-plasmid-restriction", ("Restriction map and virtual gel on the phone", "手机上的酶切图和虚拟胶", "スマホの制限酵素地図と仮想ゲル")),
    ("m-plasmid-digest", ("Digest reaction worked out on the phone", "手机上算好的酶切反应", "スマホで計算した制限酵素反応")),
]


def c_kits():
    rows = ""
    kits = ["KOD FX Neo", "Q5 High-Fidelity", "Phusion Plus", "Ex Taq", "KOD One", "PrimeSTAR Max", "OneTaq"]
    for k, name in enumerate(kits):
        x, y = 24 + (k % 2) * 160, 26 + (k // 2) * 34
        on = k == 1
        rows += (f'<rect x="{x}" y="{y}" width="150" height="26" rx="13" fill="{gen.PUR if on else "#ffffff"}" '
                 f'stroke="{gen.PUR if on else "#c9b8e6"}" stroke-width="2"></rect>'
                 f'<text x="{x + 75}" y="{y + 17.5}" text-anchor="middle" font-size="12.5" font-weight="700" '
                 f'fill="{"#ffffff" if on else gen.INK}" font-family="DM Sans,sans-serif">{name}</text>')
    rows += (f'<rect x="184" y="128" width="150" height="26" rx="13" fill="none" stroke="{gen.GRN}" stroke-width="2" stroke-dasharray="5 4"></rect>'
             f'<text x="259" y="145.5" text-anchor="middle" font-size="12.5" font-weight="700" fill="#11503f" font-family="DM Sans,sans-serif">+ your own</text>')
    rows += (f'<text x="24" y="182" font-size="13" font-weight="700" fill="{gen.INK}" font-family="DM Sans,sans-serif">'
             f'n = 8 + 1   →   master mix ×9</text>')
    return rows


def c_buffer():
    return (f'<rect x="24" y="22" width="150" height="146" rx="12" fill="#ffffff" stroke="{gen.INK}" stroke-width="3"></rect>'
            f'<text x="40" y="52" font-size="14" font-weight="700" fill="{gen.INK}" font-family="DM Sans,sans-serif">EcoRI + XhoI</text>'
            + "".join(f'<rect x="40" y="{68 + 22 * k}" width="118" height="14" rx="7" fill="{c}"></rect>'
                      for k, c in enumerate((gen.LAV2, "#dfe7e1", "#dfe7e1")))
            + f'<text x="46" y="79" font-size="10.5" font-weight="700" fill="{gen.PURD}" font-family="DM Sans,sans-serif">Buffer: recommended</text>'
            + f'<circle cx="214" cy="56" r="14" fill="{gen.PUR}"></circle><text x="214" y="61" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">!</text>'
            + f'<text x="236" y="52" font-size="12.5" font-weight="700" fill="{gen.INK}" font-family="DM Sans,sans-serif">Dam / Dcm</text>'
            + f'<text x="236" y="68" font-size="11" fill="{gen.MUTED}" font-family="DM Sans,sans-serif">methylation</text>'
            + f'<circle cx="214" cy="116" r="14" fill="{gen.GRN}"></circle><text x="214" y="121" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">!</text>'
            + f'<text x="236" y="112" font-size="12.5" font-weight="700" fill="{gen.INK}" font-family="DM Sans,sans-serif">enzyme &gt; 10 %</text>'
            + f'<text x="236" y="128" font-size="11" fill="{gen.MUTED}" font-family="DM Sans,sans-serif">too much glycerol</text>')


SECTIONS = [
    (("Start from the plasmid", "从质粒直接开始", "プラスミドから始める"),
     ("On a plasmid's page, tap Digest, PCR or Sequencing and the template comes with it. On the computer and on the phone.",
      "在质粒页点「酶切」「PCR」「测序」，模板直接带上。电脑和手机都有。",
      "プラスミドのページで「制限酵素」「PCR」「シーケンス」を押すと、テンプレートがそのまま入ります。PC でもスマホでも。"),
     ("shot", "m-plasmid-pcr")),
    (("A PCR card that checks your primers", "PCR 卡片，先帮你看引物", "プライマーを確かめる PCR カード"),
     ("Pick two primers to see where they bind, the product size (also across the origin of a circular plasmid), Tm, a suggested annealing temperature and the band to expect. If the two Tm values are more than 5 °C apart, it tells you.",
      "选好两条引物，就能看到结合位置、产物大小（环状质粒跨起点也算）、Tm、建议的退火温度和预期条带。两条引物 Tm 差超过 5 °C 会提醒你。",
      "2 本のプライマーを選ぶと、結合位置、産物サイズ（環状プラスミドの起点をまたぐ場合も）、Tm、推奨アニーリング温度、予想バンドがわかります。Tm の差が 5 °C を超えると知らせます。"),
     ("shot", "d-plasmid-primer")),
    (("Kits built in, mixes worked out", "试剂盒内置，体系算好", "キット内蔵、反応液も計算"),
     ("Seven PCR kits are built in: KOD FX Neo, Q5, Phusion Plus, Ex Taq, KOD One, PrimeSTAR Max and OneTaq. Mixes are scaled to your samples plus one, and your own recipes are saved for next time.",
      "内置 7 种 PCR 试剂盒：KOD FX Neo、Q5、Phusion Plus、Ex Taq、KOD One、PrimeSTAR Max、OneTaq。按样品数 +1 算好 master mix；自己的配方存下来，下次直接选。",
      "KOD FX Neo、Q5、Phusion Plus、Ex Taq、KOD One、PrimeSTAR Max、OneTaq の 7 種類の PCR キットを内蔵。サンプル数 +1 でマスターミックスを計算し、自分のレシピも保存できます。"),
     ("svg", c_kits, "#f6f8f5", "Seven PCR kits, one selected, and a dashed slot for your own")),
    (("See the gel before you cut", "切之前先看胶", "切る前にゲルを見る"),
     ("Choose from 272 enzymes to see cut sites, the ends and fragment sizes, then a virtual gel next to NEB 1 kb Plus, λ-HindIII or a 1 kb ladder.",
      "272 种酶任你选：切点、切完的末端、片段大小，再跑一块虚拟胶，marker 可选 NEB 1 kb Plus、λ-HindIII 或 1 kb ladder。",
      "272 種類の酵素から選んで、切断部位、末端、断片サイズを確認。NEB 1 kb Plus、λ-HindIII、1 kb ラダーと並べた仮想ゲルも。"),
     ("shot", "d-notes-digest")),
    (("Buffer and warnings, before you start", "缓冲液和提醒，开始前就知道", "始める前にバッファーと注意点"),
     ("Pasero suggests a buffer for Takara, NEB or Toyobo enzymes, warns when methylation may block a site, and flags an enzyme volume above a tenth of the reaction, where glycerol starts to hurt the cut.",
      "按 Takara、NEB、Toyobo 推荐缓冲液；甲基化可能挡住切点时会提醒；酶加到反应体积的十分之一以上（甘油太多，切不好）也会提醒。",
      "Takara、NEB、Toyobo の酵素に合うバッファーを提案。メチル化で切れない可能性や、酵素が反応液の 10 分の 1 を超える（グリセロール過多）場合も知らせます。"),
     ("svg", c_buffer, "#f6f8f5", "A digest card with a recommended buffer and two warnings")),
    (("Saved in the note, ready to repeat", "存进笔记，下次照着做", "ノートに保存、次も同じように"),
     ("The reaction card stays in your note. Reuse the note next time and the mix is worked out again for that day's samples.",
      "反应卡片存在笔记里。下次复用这条笔记，按当天的样品数重新算体系。",
      "反応カードはノートに残ります。次回ノートを再利用すると、その日のサンプル数で計算し直します。"),
     ("shot", "m-plasmid-digest")),
]


def shot_img(slot, alt, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="{SHOT}{slot}.en.webp" data-shot="{slot}" alt="{html.escape(alt[0])}" '
            f'data-en-alt="{html.escape(alt[0])}" data-zh-alt="{html.escape(alt[1])}" data-ja-alt="{html.escape(alt[2])}" loading="lazy">')


def detail():
    slides = "".join(f'<figure class="fd-slide" id="g{k + 1}">{shot_img(s, a)}</figure>' for k, (s, a) in enumerate(GALLERY))
    thumbs = "".join(f'<button type="button" class="fd-thumb" data-go="{k + 1}" aria-label="Image {k + 1}"'
                     f'{" aria-current=\"true\"" if k == 0 else ""}>{shot_img(s, a)}</button>' for k, (s, a) in enumerate(GALLERY))
    chips = (t("Computer + phone", "电脑 + 手机", "PC + スマホ", cls="fd-chip fd-chip-g")
             + t("Digest setup: Pro (5 free)", "酶切反应配置：Pro（免费 5 次）", "制限酵素反応の設定：Pro（無料 5 回）", cls="fd-chip"))
    secs = ""
    for h, p, media in SECTIONS:
        if media[0] == "shot":
            fig = f'<div class="fd-sec-media">{shot_img(media[1], ("Screenshot: " + h[0], "截图：" + h[1], "画面：" + h[2]))}</div>'
        else:
            fig = f'<div class="fd-sec-media fd-sec-draw">{gen.svg(media[1](), media[2], media[3], 358, 190, "display:block;width:100%;height:auto")}</div>'
        secs += f'<section class="fd-sec">{fig}<div class="fd-sec-text">' + t(*h, tag="h2") + t(*p, tag="p") + '</div></section>'
    import pcr_art
    body = (header() + '<main class="fd-detail fd-nogallery fd-pstory">'
            '<div class="fd-back"><a href="features.html" aria-label="Back to features">'
            '<svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></a>'
            + t("Digest and PCR", "酶切和 PCR", "制限酵素と PCR", cls="fd-back-title") + '</div>'
            '<div class="fd-media"><div class="fd-gallery"><div class="fd-slides" id="fd-slides">' + slides + '</div>'
            f'<span class="fd-count" id="fd-count">1 / {len(GALLERY)}</span></div>'
            '<div class="fd-thumbs">' + thumbs + '</div></div>'
            '<div class="fd-head"><div class="fd-head-row"><span class="fd-num-s" aria-hidden="true">2</span>'
            + t("Run a digest or PCR", "做酶切跑PCR", "制限酵素と PCR", tag="h1") + '</div>'
            + t("Digest and PCR", "酶切和 PCR", "制限酵素と PCR", cls="fd-feat fd-feat-l")
            + t("Pick a plasmid and primers, check the virtual gel, and let Pasero work out the mix. Everything you set up is kept in your note.",
                "选好质粒和引物，先看一眼虚拟胶，反应体系交给 Pasero 算。设置好的反应都存在笔记里。",
                "プラスミドとプライマーを選び、仮想ゲルを確認したら、反応液の計算は Pasero に。設定はノートに残ります。", tag="p", cls="fd-lead")
            + f'<div class="fd-chips">{chips}</div>'
            + '<div class="fd-head-cta"><a href="download.html" class="fd-cta-dl">' + t("Free download", "免费下载", "無料ダウンロード") + '</a>'
            + '<a href="feature-sequencing.html" class="fd-cta-next">' + t("Next: 3 · Sequencing →", "下一个功能：3 · 做测序 →", "次へ：3 · シーケンス →") + '</a></div></div>'
            + pcr_art.story(t) +
            '<div class="fd-body">' + t("Feature details", "功能详情", "機能の詳細", tag="p", cls="fd-body-label") + secs + '</div>'
            '</main>'
            '<nav class="fd-bar" aria-label="Page actions">'
            '<a href="features.html" class="fd-bar-home"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 11l9-7 9 7v9H3z"/></svg>'
            + t("Home", "首页", "ホーム") + '</a>'
            '<a href="feature-sequencing.html" class="fd-bar-next">' + t("Next feature →", "下一个功能 →", "次の機能 →", cls="fd-bar-k")
            + t("3 · Sequencing", "3 · 做测序", "3 · シーケンス", cls="fd-bar-v") + '</a>'
            '<a href="download.html" class="fd-bar-dl">' + t("Free download", "免费下载", "無料ダウンロード") + '</a></nav>')
    return page("Digest and PCR — Pasero", "Plan digests and PCR from your plasmid in Pasero: virtual gel, primer checks and worked-out mixes.", body)


if __name__ == "__main__":
    open(SITE + "features.html", "w").write(feed())
    open(SITE + "feature-pcr.html", "w").write(detail())
    print("ok")


# ---------------------------------------------------------------- 工具页（卡片，白底，品牌色只做点缀）
import tools_gen as TG
TOOL_TEXT = {  # href: (en name, ja name, en desc, ja desc, cats)
    "figure.html": ("Gene and plasmid maps", "遺伝子・プラスミド図", "Type a gene name for its structure, or open a GenBank or SnapGene file.", "遺伝子名で構造図、GenBank・SnapGene ファイルも開けます。", "figures"),
    "plot.html": ("Paste to plot", "貼って作図", "Paste a table for a bar, box or dot plot, with the test chosen for you.", "表を貼ると棒・箱ひげ・ドット図に。検定も自動。", "figures math"),
    "qpcr-ddct-calculator.html": ("qPCR ΔΔCt", "qPCR ΔΔCt", "Paste Ct values for ΔCt, ΔΔCt, fold change and p values.", "Ct 値を貼ると ΔCt、ΔΔCt、倍率、p 値。", "math"),
    "protocol-organizer.html": ("Find a protocol", "プロトコルを探す", "Search Bio-protocol and STAR Protocols, get the PDF, tidy it with AI.", "Bio-protocol や STAR Protocols を検索、PDF を AI で整理。", "papers"),
    "primer-tm-calculator.html": ("Primer Tm", "プライマー Tm", "Tm, GC%, 3′ end check and reverse complement.", "Tm、GC%、3′ 末端チェック、逆相補。", "math"),
    "cell-seeding-calculator.html": ("Cell counting and seeding", "細胞計数と播種", "Hemocytometer counts to cells/mL and viability, then volumes per plate.", "血球計算盤から cells/mL と生存率、プレートごとの量まで。", "cells math"),
    "ligation-calculator.html": ("Ligation", "ライゲーション", "Insert : vector molar ratio in ng and µL.", "インサート:ベクターのモル比を ng と µL に。", "math"),
    "dilution-calculator.html": ("Dilution", "希釈", "C1V1 = C2V2, plus a serial dilution plan.", "C1V1 = C2V2 と段階希釈。", "math"),
    "dna-concentration-converter.html": ("DNA concentration", "DNA 濃度換算", "ng/µL, nM and copies/µL.", "ng/µL、nM、copies/µL を相互変換。", "math"),
    "molarity-calculator.html": ("Making solutions", "溶液の調製", "How many grams to weigh, from the molecular weight.", "分子量から何グラム量るか。", "math"),
}


ZOOM = {"primer-tm-calculator.html": 1.3, "dna-concentration-converter.html": 1.35, "ligation-calculator.html": 1.25,
        "molarity-calculator.html": 1.15, "dilution-calculator.html": 1.15, "cell-seeding-calculator.html": 1.1}


def tools_page():
    cards = ""
    for name, desc, draw, bg, h, href, tag in TG.TOOLS:
        en, ja, den, dja, cats = TOOL_TEXT[href]
        z = ZOOM.get(href, 1)
        art = draw() if z == 1 else f'<g transform="translate(90 60) scale({z}) translate(-90 -60)">{draw()}</g>'
        cards += (f'<a href="tools/{href}" class="fd-tool">'
                  + '<div class="fd-tool-art">' + gen.svg(art, "#ffffff", en, 180, 120, "display:block;width:100%;height:auto") + '</div>'
                  + t(en, name, ja, tag="h3", cls="fd-tool-name")
                  + (t("Uses AI · needs internet", "要用 AI · 需联网", "AI を使用 · ネット接続が必要", cls="fd-tool-note") if href == "protocol-organizer.html" else "")
                  + '</a>')
    body = (header("tools") + '<main class="fd-main fd-tools-main">'
            + t("10 free tools. No sign-up.", "10 个免费工具，无需注册", "無料ツール 10 個、登録不要", tag="h1", cls="fd-tools-h")
            + '<p class="fd-tools-lead">'
            + t("Once the page has loaded, they keep working offline.", "网页加载好后，断网也能用。", "ページを読み込めば、オフラインでも使えます。")
            + ' <a href="download.html">' + t("More free features: download Pasero →", "更多免费功能，点击下载 Pasero →", "もっと無料の機能を：Pasero をダウンロード →") + '</a></p>'
            '<div class="fd-tools-grid">' + cards + '</div>'
            '</main>')
    return page("Free lab tools — Pasero", "Ten free lab tools from Pasero. No sign-up; they keep working offline once loaded.", body)


if __name__ == "__main__":
    open(SITE + "tools.html", "w").write(tools_page())
    print("tools ok")
