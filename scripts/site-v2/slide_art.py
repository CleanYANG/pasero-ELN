"""Drawn pictures for the Slides page (figures and icons are part of it now). Checked against the app:
presentation_studio.py (four outputs sharing one editor and one PPTX export: lab meeting by rules with no AI; journal club,
conference talk and poster with Pasero AI; original images never leave the computer), presentation_layout.py (poster sizes
A0 / A1 / 48 in), figure_library.py and the figure canvas (gene structure drawn to scale with a scale bar, genes looked up
in Ensembl, plasmids from the library as a ring or a line), icons: about 2,100 from Bioicons plus the app's own."""
import math
from story_art import tx, svg, _ic, INK, PUR, PURD, LAV, LAV2, MINT, GRN, GRNL, PAPER, MUTED
from pcr_art import _pt, _arc

ORG, BLU, LINE = "#e0862f", "#3d7ebf", "#dfe7e1"
AI = ("needs AI", "要用 AI", "AI を使用")
NOAI = ("no AI", "不用 AI", "AI 不要")


def _bars(x, y, w, h, star=True):
    """A small bar chart with error bars inside the box x,y,w,h."""
    b = f'<path d="M{x} {y}V{y + h}H{x + w}" fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>'
    hs, cols = (.82, .46, .3), (MUTED, PUR, PUR)
    bw = w * .2
    for k, (f, col) in enumerate(zip(hs, cols)):
        bx = x + w * (.12 + k * .29)
        top = y + h * (1 - f)
        b += f'<rect x="{bx:.1f}" y="{top:.1f}" width="{bw:.1f}" height="{h * f - 1:.1f}" rx="2" fill="{col}" fill-opacity="{.5 if k == 0 else .85 if k == 1 else .6}"/>'
        b += f'<path d="M{bx + bw / 2:.1f} {top - h * .09:.1f}V{top + h * .07:.1f}" stroke="{INK}" stroke-width="1.6"/>'
    if star:
        b += f'<path d="M{x + w * .22:.1f} {y + h * .02:.1f}H{x + w * .8:.1f}" stroke="{INK}" stroke-width="1.4"/>' + tx(x + w * .51, y + h * .02 - 3, "**", h * .13, INK, 700, "middle")
    return b


def _lines(x, y, widths, gap=14, h=7, first=None):
    out = ""
    for k, w in enumerate(widths):
        out += f'<rect x="{x}" y="{y + k * gap}" width="{w}" height="{h}" rx="{h / 2}" fill="{first if (first and k == 0) else LINE}"/>'
    return out


def hero():
    """Notes on the left, one slide on the right, nothing boxed: the card itself is the surface."""
    from data_art import _plot
    b = tx(10, 110, "", 22, MUTED, 600, tri=("Notes", "笔记", "ノート"))
    for k in range(3):   # three ticked notes
        y = 140 + k * 124
        b += f'<rect x="10" y="{y}" width="38" height="38" rx="10" fill="{GRN}"/><path d="M19 {y + 19}l8 8l12 -15" fill="none" stroke="#fff" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/>'
        b += _lines(66, y + 2, ((150, 132, 144)[k], (112, 96, 104)[k]), 24, 12, first="#c9d3cc")
        b += f'<path d="M10 {y + 82}H222" stroke="{LINE}" stroke-width="2"/>'
    b += f'<path d="M242 318H292" stroke="{GRN}" stroke-width="7" stroke-linecap="round"/><path d="M276 300l18 18l-18 18" fill="none" stroke="{GRN}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    sx = 322
    b += f'<rect x="{sx}" y="16" width="362" height="64" rx="16" fill="{LAV}"/>' + tx(sx + 20, 58, "", 22, PURD, 700, tri=("Sox9 knock-down lowers Amh", "敲低 Sox9，Amh 下降", "Sox9 ノックダウンで Amh が低下"))
    b += _plot(sx + 12, 136, 200, 340, k=1.45)
    for k, w in enumerate((108, 92, 100)):
        yy = 190 + k * 104
        b += f'<circle cx="{sx + 250}" cy="{yy + 7}" r="7" fill="{PUR}"/>' + _lines(sx + 268, yy, (w - 12, w - 40), 24, 12)
    ty = 584
    for k in range(5):
        x = sx + k * 74
        on = k == 1
        b += f'<rect x="{x}" y="{ty}" width="64" height="44" rx="9" fill="{LAV if on else PAPER}"' + (f' stroke="{PUR}" stroke-width="3"' if on else "") + '/>'
        b += f'<rect x="{x + 9}" y="{ty + 9}" width="{30 if k else 40}" height="6" rx="3" fill="{LAV2 if on else "#d3dcd6"}"/>' + _lines(x + 9, ty + 23, (44, 34), 9, 5, first="#d3dcd6")
    b += f'<rect x="8" y="580" width="186" height="52" rx="26" fill="{INK}"/>' + tx(101, 614, "", 19, "#fff", 600, "middle", tri=("Export PPTX", "导出 PPTX", "PPTX に出力"))
    return svg(690, 640, b, "Ticked notes turned into a slide with the result figure, and the strip of slides below")


def kinds():
    items = [(("Lab meeting", "组会汇报", "ラボミーティング"), NOAI, False), (("Journal club", "读论文", "論文紹介"), AI, True),
             (("Conference talk", "学会报告", "学会発表"), AI, True), (("Poster", "学会海报", "学会ポスター"), AI, True)]
    b = ""
    for k, (name, tag, ai) in enumerate(items):
        y = 2 + k * 60
        if k:
            b += f'<path d="M6 {y}H414" stroke="{LINE}" stroke-width="2"/>'
        b += tx(8, y + 38, "", 21, INK, 600, tri=name)
        b += (f'<rect x="298" y="{y + 14}" width="114" height="34" rx="17" fill="{LAV}" stroke="{PUR}" stroke-width="2"/>' + tx(355, y + 37, "", 15, PURD, 600, "middle", tri=tag)) if ai else \
             (f'<rect x="298" y="{y + 14}" width="114" height="34" rx="17" fill="{MINT}"/>' + tx(355, y + 37, "", 15, "#11503f", 600, "middle", tri=tag))
    return svg(420, 244, b, "Four outputs: lab meeting without AI; journal club, conference talk and poster with AI")


def paper():
    """A paper becomes slides. Soft shapes only, no outlines."""
    b = f'<path d="M24 6H104l34 34V190a12 12 0 0 1 -12 12H24a12 12 0 0 1 -12 -12V18a12 12 0 0 1 12 -12z" fill="{PAPER}"/><path d="M104 6V40H138z" fill="#d3dcd6"/>'
    b += f'<rect x="28" y="28" width="52" height="24" rx="6" fill="#c8444a"/>' + tx(54, 46, "PDF", 14, "#fff", 700, "middle")
    b += _lines(28, 70, (92, 76, 88, 62), 16, 8, first="#c9d3cc") + f'<rect x="28" y="140" width="60" height="44" rx="6" fill="{MINT}"/>' + _lines(98, 146, (28, 22, 26), 13, 7)
    b += f'<path d="M158 104H204" stroke="{GRN}" stroke-width="6" stroke-linecap="round"/><path d="M190 88l16 16l-16 16" fill="none" stroke="{GRN}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    for k, col in enumerate(("#e3e9e4", "#ebf0ec")):
        b += f'<rect x="{232 + k * 14}" y="{22 + k * 14}" width="160" height="110" rx="12" fill="{col}"/>'
    b += f'<rect x="260" y="50" width="160" height="26" rx="10" fill="{LAV}"/><rect x="260" y="76" width="160" height="100" rx="0" fill="{PAPER}"/><path d="M260 164h160v2a10 10 0 0 1 -10 10h-140a10 10 0 0 1 -10 -10z" fill="{PAPER}"/>'
    b += f'<rect x="272" y="58" width="84" height="10" rx="5" fill="{LAV2}"/><rect x="272" y="90" width="58" height="60" rx="6" fill="{MINT}"/>' + _lines(342, 96, (64, 52, 58), 18, 9, first="#c9d3cc")
    b += f'<rect x="14" y="222" width="24" height="19" rx="5" fill="none" stroke="{GRN}" stroke-width="2.8"/><path d="M19 222v-7a7 7 0 0 1 14 0v7" fill="none" stroke="{GRN}" stroke-width="2.8"/>'
    b += tx(50, 238, "", 15, "#11503f", 600, tri=("Figures stay on your computer; the AI reads text only", "原图不离开电脑，AI 只读文字", "図は PC の外に出ません。AI が読むのは文字だけ"))
    return svg(430, 250, b, "A paper turned into journal-club slides; the figures stay on the computer")


def locus():
    y = 76
    b = tx(14, 28, "Sox9", 19, INK, 700) + tx(70, 28, "", 13, MUTED, 500, tri=("from Ensembl, drawn to scale", "从 Ensembl 取，按比例画", "Ensembl から取得、縮尺どおり"))
    b += f'<path d="M20 {y}H500" stroke="{INK}" stroke-width="2.5"/>'
    for x0, w, utr in ((20, 34, True), (54, 70, False), (214, 44, False), (360, 96, False), (456, 44, True)):
        b += f'<rect x="{x0}" y="{y - (10 if utr else 17)}" width="{w}" height="{20 if utr else 34}" rx="3" fill="{LAV2 if utr else PUR}" stroke="{INK}" stroke-width="2"/>'
    for x in (160, 310):
        b += f'<path d="M{x - 6} {y - 6}l7 6l-7 6" fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
    for x, lab in ((89, "E1"), (236, "E2"), (408, "E3")):
        b += tx(x, y + 38, lab, 12.5, MUTED, 600, "middle")
    b += f'<path d="M396 {y + 62}H500M396 {y + 56}v12M500 {y + 56}v12" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>' + tx(448, y + 86, "1 kb", 13, INK, 600, "middle")
    b += f'<path d="M110 {y - 34}v16" stroke="{GRN}" stroke-width="3"/><path d="M110 {y - 34}h22" stroke="{GRN}" stroke-width="3" stroke-linecap="round"/><path d="M126 {y - 40}l7 6l-7 6" fill="none" stroke="{GRN}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>' + tx(140, y - 30, "gRNA-1", 12.5, "#11503f", 600)
    # a plasmid ring from the library
    cx, cy, r = 596, 96, 64
    b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#a9b4ad" stroke-width="4"/>'
    for a0, a1, col in ((10, 80, PUR), (110, 170, GRN), (205, 250, ORG), (285, 335, BLU)):
        b += f'<path d="{_arc(cx, cy, r, a0, a1)}" fill="none" stroke="{col}" stroke-width="13"/>'
    b += tx(cx, cy - 2, "pCAG-hyg", 14, INK, 700, "middle") + tx(cx, cy + 16, "5,428 bp", 11.5, MUTED, 500, "middle")
    b += tx(cx, 190, "", 12.5, MUTED, 500, "middle", tri=("from your library", "从库里选", "ライブラリから"))
    return svg(680, 200, b, "A gene drawn to scale with exons, a guide RNA and a scale bar, next to a plasmid map from the library")


def _glyph(kind, cx, cy):
    s = f'stroke="{INK}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"'
    if kind == "tube":
        return f'<path d="M{cx - 9} {cy - 20}H{cx + 9}V{cy + 8}a9 9 0 0 1 -18 0z" fill="#fff" {s}/><path d="M{cx - 9} {cy - 2}H{cx + 9}V{cy + 8}a9 9 0 0 1 -18 0z" fill="{LAV2}" {s}/><path d="M{cx - 12} {cy - 20}H{cx + 12}" {s}/>'
    if kind == "flask":
        return f'<path d="M{cx - 6} {cy - 20}V{cy - 6}L{cx - 18} {cy + 16}a3 3 0 0 0 3 4H{cx + 15}a3 3 0 0 0 3 -4L{cx + 6} {cy - 6}V{cy - 20}" fill="#fff" {s}/><path d="M{cx - 13} {cy + 6}H{cx + 13}L{cx + 18} {cy + 16}a3 3 0 0 1 -3 4H{cx - 15}a3 3 0 0 1 -3 -4z" fill="{MINT}" {s}/><path d="M{cx - 9} {cy - 20}H{cx + 9}" {s}/>'
    if kind == "dish":
        return f'<ellipse cx="{cx}" cy="{cy + 4}" rx="22" ry="10" fill="{MINT}" {s}/><path d="M{cx - 22} {cy - 4}v8M{cx + 22} {cy - 4}v8" {s}/><ellipse cx="{cx}" cy="{cy - 4}" rx="22" ry="10" fill="#fff" {s}/><circle cx="{cx - 7}" cy="{cy - 5}" r="2.5" fill="{GRN}"/><circle cx="{cx + 6}" cy="{cy - 2}" r="2.5" fill="{GRN}"/><circle cx="{cx + 2}" cy="{cy - 8}" r="2" fill="{GRN}"/>'
    if kind == "cell":
        return f'<path d="M{cx - 20} {cy + 2}c-3 -13 9 -23 21 -22c13 0 22 8 21 19c0 13 -11 21 -23 21c-10 0 -18 -7 -19 -18z" fill="#fff" {s}/><circle cx="{cx + 2}" cy="{cy}" r="8" fill="{PUR}" fill-opacity=".7" stroke="{INK}" stroke-width="2"/>'
    if kind == "dna":
        d1 = f"M{cx - 22} {cy - 10}C{cx - 11} {cy - 10} {cx - 11} {cy + 10} {cx} {cy + 10}S{cx + 11} {cy - 10} {cx + 22} {cy - 10}"
        d2 = f"M{cx - 22} {cy + 10}C{cx - 11} {cy + 10} {cx - 11} {cy - 10} {cx} {cy - 10}S{cx + 11} {cy + 10} {cx + 22} {cy + 10}"
        return f'<path d="M{cx - 14} {cy - 6}v12M{cx - 5} {cy - 4}v8M{cx + 5} {cy - 4}v8M{cx + 14} {cy - 6}v12" stroke="#a9b4ad" stroke-width="2"/><path d="{d1}" fill="none" stroke="{PUR}" stroke-width="3" stroke-linecap="round"/><path d="{d2}" fill="none" stroke="{GRN}" stroke-width="3" stroke-linecap="round"/>'
    if kind == "antibody":
        return f'<path d="M{cx} {cy + 20}V{cy}M{cx} {cy}L{cx - 15} {cy - 18}M{cx} {cy}L{cx + 15} {cy - 18}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><path d="M{cx - 7} {cy - 2}L{cx - 22} {cy - 14}M{cx + 7} {cy - 2}L{cx + 22} {cy - 14}" fill="none" stroke="{PUR}" stroke-width="4" stroke-linecap="round"/>'
    if kind == "virus":
        out = f'<circle cx="{cx}" cy="{cy}" r="13" fill="{LAV2}" {s}/>'
        for k in range(8):
            a = math.radians(k * 45)
            out += f'<path d="M{cx + 13 * math.cos(a):.1f} {cy + 13 * math.sin(a):.1f}L{cx + 20 * math.cos(a):.1f} {cy + 20 * math.sin(a):.1f}" {s}/><circle cx="{cx + 21.5 * math.cos(a):.1f}" cy="{cy + 21.5 * math.sin(a):.1f}" r="2.6" fill="{PUR}"/>'
        return out
    if kind == "mito":
        return f'<rect x="{cx - 24}" y="{cy - 13}" width="48" height="26" rx="13" fill="#fdeedd" {s}/><path d="M{cx - 15} {cy + 5}v-9q4 -5 7 0v9q4 5 7 0v-9q4 -5 7 0v9" fill="none" stroke="{ORG}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
    if kind == "plate":
        out = f'<rect x="{cx - 24}" y="{cy - 16}" width="48" height="32" rx="5" fill="#fff" {s}/>'
        for r in range(2):
            for i in range(3):
                out += f'<circle cx="{cx - 14 + i * 14}" cy="{cy - 7 + r * 14}" r="4.6" fill="{MINT if (r + i) % 2 else LAV2}" stroke="{INK}" stroke-width="1.5"/>'
        return out
    if kind == "pipette":
        return f'<path d="M{cx + 12} {cy - 22}l8 8l-22 22l-8 2l-8 10l-2 -2l10 -8l2 -8z" fill="#fff" {s}/><path d="M{cx + 6} {cy - 16}l8 8" {s}/><circle cx="{cx - 20}" cy="{cy + 20}" r="2.6" fill="{BLU}"/>'
    if kind == "mouse":
        return f'<path d="M{cx - 18} {cy + 10}c-2 -16 10 -22 22 -20c10 2 16 8 20 16c2 4 -2 6 -8 6H{cx - 12}c-4 0 -6 -1 -6 -2z" fill="#fff" {s}/><circle cx="{cx + 2}" cy="{cy - 12}" r="6" fill="{LAV2}" {s}/><circle cx="{cx + 14}" cy="{cy + 2}" r="1.8" fill="{INK}"/><path d="M{cx - 18} {cy + 10}c-10 2 -10 -12 -4 -14" fill="none" {s}/>'
    return f'<rect x="{cx - 20}" y="{cy - 14}" width="40" height="28" rx="14" fill="{MINT}" {s}/><path d="M{cx - 20} {cy}H{cx + 20}" {s}/>'  # receptor / capsule


def icons():
    kinds_ = ["tube", "flask", "dish", "cell", "dna", "antibody", "virus", "mito", "plate", "pipette", "mouse", "capsule"]
    b = ""
    for k, kind in enumerate(kinds_):
        x, y = 44 + (k % 6) * 88, 42 + (k // 6) * 90
        b += f'<g transform="translate({x} {y}) scale(1.42) translate({-x} {-y})">{_glyph(kind, x, y)}</g>'
    return svg(528, 176, b, "A set of science icons: tubes, flasks, dishes, cells, DNA, antibodies and more")


def poster():
    """A portrait poster as a soft sheet, no outline."""
    from data_art import _plot
    b = f'<rect x="92" y="6" width="252" height="340" rx="12" fill="{PAPER}"/>'
    b += f'<path d="M92 68V18a12 12 0 0 1 12 -12H332a12 12 0 0 1 12 12V68z" fill="{LAV}"/>'
    b += f'<rect x="110" y="24" width="168" height="13" rx="6.5" fill="{PUR}"/><rect x="110" y="46" width="108" height="9" rx="4.5" fill="{LAV2}"/>'
    cols = [108, 188, 268]
    for x in cols:
        b += f'<rect x="{x}" y="84" width="62" height="10" rx="5" fill="{LAV2}"/>' + _lines(x, 102, (62, 54, 60), 13, 7, first="#d3dcd6")
    b += _plot(112, 152, 56, 62, big=False, k=1.2)
    b += f'<circle cx="219" cy="184" r="24" fill="none" stroke="#a9b4ad" stroke-width="4"/><path d="{_arc(219, 184, 24, 10, 110)}" fill="none" stroke="{PUR}" stroke-width="8"/>'
    b += f'<rect x="268" y="152" width="62" height="64" rx="6" fill="{MINT}"/>'
    for x in cols:
        b += f'<rect x="{x}" y="236" width="62" height="10" rx="5" fill="{LAV2}"/>' + _lines(x, 254, (60, 52, 62, 42, 56), 13, 7, first="#d3dcd6")
    b += f'<path d="M64 6V346M56 6h16M56 346h16" stroke="{PUR}" stroke-width="2.6" stroke-linecap="round"/>' + tx(48, 184, "A0", 20, PURD, 700, "end")
    return svg(420, 352, b, "A portrait A0 conference poster laid out in three columns")


BIG = ("Slides come out of your notes. No flipping back and forth.", "幻灯片从笔记里来，不用两边来回翻。", "スライドはノートから。行ったり来たりしません。")
CARDS = [
    ("ps-hero", hero, ("Tick the notes, get the slides", "勾几条笔记，就排成幻灯片", "ノートを選ぶと、スライドに"),
     [("Your result figures go in unchanged. Edit any slide, then export a PPTX", "结果图原样放进去。每一张都能改，改完导出 PPTX", "結果図はそのまま入ります。どのスライドも編集でき、PPTX に出力")]),
    ("ps-pick", kinds, ("Four things it can make", "能做四种", "作れるものは 4 種類"),
     [("Lab-meeting slides are built by rules, no AI. The other three use Pasero AI", "组会汇报按规则生成，不用 AI。另外三种用 Pasero AI", "ラボミーティングはルールで作成、AI 不要。ほかの 3 つは Pasero AI を使用")]),
    ("ps-mix", paper, ("A paper into journal-club slides", "一篇论文，变成文献汇报", "論文を、論文紹介スライドに"),
     [("needs AI", "要用 AI", "AI を使用", "ps-ai"),
      ("From a paper in your library or a PDF you drop in", "从文献库里选，或者拖一份 PDF 进来", "文献ライブラリから、または PDF をドロップ")]),
    ("ps-plate", locus, ("Genes and plasmids, drawn to scale", "基因和质粒，按比例画", "遺伝子とプラスミドを縮尺どおりに"),
     [("Type a gene name for its exons and a scale bar; pick a plasmid from your library. Send the figure straight to a slide", "输基因名，外显子和比例尺都画好；质粒直接从库里选。画完直接送进幻灯片", "遺伝子名を入れるとエクソンとスケールバーまで。プラスミドはライブラリから。図はそのままスライドへ")]),
    ("ps-digest", poster, ("A poster for your conference", "学会海报", "学会ポスター"),
     [("needs AI", "要用 AI", "AI を使用", "ps-ai"),
      ("A0, A1 or 48 in, from the notes and results you pick", "A0、A1、48 英寸，从你选的笔记和结果排出来", "A0・A1・48 インチ。選んだノートと結果から")]),
    ("ps-sync", icons, ("Icons for your figures", "插图用的图标", "図に使えるアイコン"),
     [("More than 2,000 science icons", "2,000 多个科研图标", "2,000 以上の科学アイコン", "ps-hl"),
      ("Tubes, cells, mice, instruments. Drag them onto the canvas next to your gene or plasmid", "管子、细胞、小鼠、仪器，拖到画布上，和基因、质粒放在一起", "チューブ・細胞・マウス・機器。遺伝子やプラスミドと同じキャンバスに")]),
]


def story(t, base=""):
    out = '<div class="ps ps-slide">' + t(*BIG, tag="p", cls="ps-big") + '<div class="ps-grid">'
    for cls, draw, title, lines in CARDS:
        cap = t(*title, tag="b") + "".join(t(*ln[:3], cls=ln[3] if len(ln) > 3 else "") for ln in lines)
        out += f'<figure class="ps-card {cls}"><figcaption>{cap}</figcaption><div class="ps-art">{draw()}</div></figure>'
    return out + '</div></div>'
