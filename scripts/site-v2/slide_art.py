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
    b = ""
    for k in range(3):  # a stack of notes
        x, y = 14 + k * 10, 108 - k * 12
        b += f'<rect x="{x}" y="{y}" width="150" height="190" rx="14" fill="#fff" stroke="{INK if k == 2 else "#c9d3cc"}" stroke-width="{2.5 if k == 2 else 2}"/>'
    b += tx(50, 112, "", 12.5, MUTED, 600, tri=("Note", "笔记", "ノート")) + _lines(50, 124, (96, 78, 88), 13, 6)
    b += _bars(56, 178, 84, 64, star=False) + _lines(50, 256, (90, 60), 12, 6)
    b += f'<path d="M204 196H246" stroke="{GRN}" stroke-width="4" stroke-linecap="round"/><path d="M236 184l12 12l-12 12" fill="none" stroke="{GRN}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    sx, sy, sw, sh = 268, 62, 360, 262
    b += f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="14" fill="#fff" stroke="{INK}" stroke-width="3"/>'
    b += f'<path d="M{sx + 1.5} {sy + 46}V{sy + 14}a12.5 12.5 0 0 1 12.5 -12.5H{sx + sw - 14}a12.5 12.5 0 0 1 12.5 12.5V{sy + 46}z" fill="{LAV}"/>'
    b += tx(sx + 20, sy + 31, "", 15.5, PURD, 700, tri=("Sox9 knock-down lowers Amh", "敲低 Sox9，Amh 下降", "Sox9 ノックダウンで Amh が低下"))
    b += _bars(sx + 30, sy + 78, 150, 150)
    b += tx(sx + 105, sy + 250, "", 11, MUTED, 500, "middle", tri=("your result, unchanged", "结果图原样放进来", "結果図はそのまま"))
    for k, w in enumerate((126, 110, 118)):
        yy = sy + 96 + k * 44
        b += f'<circle cx="{sx + 212}" cy="{yy + 4}" r="4" fill="{PUR}"/>' + _lines(sx + 226, yy, (w, w - 34), 13, 7)
    ty = 356
    for k in range(5):
        x = 268 + k * 74
        on = k == 1
        b += f'<rect x="{x}" y="{ty}" width="64" height="42" rx="7" fill="#fff" stroke="{PUR if on else "#c9d3cc"}" stroke-width="{3 if on else 1.8}"/>'
        b += f'<rect x="{x + 7}" y="{ty + 7}" width="{30 if k else 40}" height="5" rx="2.5" fill="{LAV2 if on else LINE}"/>'
        b += (f'<rect x="{x + 8}" y="{ty + 17}" width="20" height="18" rx="2" fill="{MINT}"/>' if k % 2 else _lines(x + 7, ty + 18, (44, 36), 8, 4)) + (_lines(x + 34, ty + 19, (22, 18), 8, 4) if k % 2 else "")
    b += f'<rect x="14" y="356" width="112" height="42" rx="21" fill="{INK}"/>' + tx(70, 383, "", 14, "#fff", 600, "middle", tri=("Export PPTX", "导出 PPTX", "PPTX に出力"))
    return svg(640, 412, b, "Notes turned into a slide with the result figure, and the strip of slides below")


def kinds():
    items = [(("Lab meeting", "组会汇报", "ラボミーティング"), NOAI, False), (("Journal club", "读论文", "論文紹介"), AI, True),
             (("Conference talk", "学会报告", "学会発表"), AI, True), (("Poster", "学会海报", "学会ポスター"), AI, True)]
    b = ""
    for k, (name, tag, ai) in enumerate(items):
        x, y = 6 + (k % 2) * 208, 6 + (k // 2) * 110
        b += f'<rect x="{x}" y="{y}" width="200" height="100" rx="16" fill="#fff" stroke="{LINE}" stroke-width="2"/>'
        if k == 3:   # poster: portrait
            b += f'<rect x="{x + 22}" y="{y + 16}" width="46" height="66" rx="5" fill="{PAPER}" stroke="{INK}" stroke-width="2"/><rect x="{x + 22}" y="{y + 16}" width="46" height="14" rx="5" fill="{LAV2}"/>'
            b += _lines(x + 28, y + 38, (14, 14, 14), 12, 6) + f'<rect x="{x + 47}" y="{y + 38}" width="15" height="30" rx="2" fill="{MINT}"/>'
        else:
            b += f'<rect x="{x + 14}" y="{y + 24}" width="66" height="46" rx="6" fill="{PAPER}" stroke="{INK}" stroke-width="2"/><rect x="{x + 21}" y="{y + 31}" width="34" height="6" rx="3" fill="{LAV2}"/>'
            b += (f'<rect x="{x + 22}" y="{y + 44}" width="20" height="18" rx="2" fill="{MINT}"/>' + _lines(x + 48, y + 46, (24, 18), 9, 5)) if k != 1 else (_lines(x + 22, y + 44, (50, 42, 46), 8, 4))
        b += tx(x + 92, y + 44, "", 15, INK, 700, tri=name)
        b += (f'<rect x="{x + 92}" y="{y + 56}" width="78" height="24" rx="12" fill="{LAV}" stroke="{PUR}" stroke-width="1.5"/>' + tx(x + 131, y + 73, "", 12, PURD, 600, "middle", tri=tag)) if ai else \
             (f'<rect x="{x + 92}" y="{y + 56}" width="78" height="24" rx="12" fill="{MINT}"/>' + tx(x + 131, y + 73, "", 12, "#11503f", 600, "middle", tri=tag))
    return svg(420, 222, b, "Four outputs: lab meeting without AI; journal club, conference talk and poster with AI")


def paper():
    b = f'<path d="M22 8H96l30 30V170a10 10 0 0 1 -10 10H22a10 10 0 0 1 -10 -10V18a10 10 0 0 1 10 -10z" fill="#fff" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/><path d="M96 8V38H126" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
    b += f'<rect x="26" y="26" width="42" height="20" rx="5" fill="#c8444a"/>' + tx(47, 41, "PDF", 12, "#fff", 700, "middle")
    b += _lines(26, 60, (84, 70, 80, 56), 13, 6) + f'<rect x="26" y="118" width="56" height="42" rx="4" fill="{MINT}"/>' + _lines(90, 124, (24, 20, 22), 11, 5)
    b += f'<path d="M146 94H184" stroke="{GRN}" stroke-width="4" stroke-linecap="round"/><path d="M174 82l12 12l-12 12" fill="none" stroke="{GRN}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    for k in range(3):
        x, y = 206 + k * 16, 52 + k * 16
        b += f'<rect x="{x}" y="{y}" width="170" height="104" rx="10" fill="#fff" stroke="{INK if k == 2 else "#c9d3cc"}" stroke-width="{2.5 if k == 2 else 2}"/>'
    b += f'<rect x="252" y="98" width="84" height="8" rx="4" fill="{LAV2}"/><rect x="252" y="118" width="54" height="48" rx="4" fill="{MINT}"/>' + _lines(316, 122, (56, 46, 52), 14, 6)
    b += f'<rect x="14" y="204" width="20" height="16" rx="4" fill="none" stroke="{GRN}" stroke-width="2.4"/><path d="M18 204v-6a6 6 0 0 1 12 0v6" fill="none" stroke="{GRN}" stroke-width="2.4"/>'
    b += tx(44, 218, "", 13.5, "#11503f", 600, tri=("Figures stay on your computer; the AI reads text only", "原图不离开电脑，AI 只读文字", "図は PC の外に出ません。AI が読むのは文字だけ"))
    return svg(420, 230, b, "A paper turned into journal-club slides; the figures stay on the computer")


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
        x, y = 4 + (k % 6) * 86, 4 + (k // 6) * 86
        b += f'<rect x="{x}" y="{y}" width="76" height="76" rx="16" fill="{PAPER}" stroke="{LINE}" stroke-width="1.5"/>' + _glyph(kind, x + 38, y + 38)
    return svg(520, 172, b, "A grid of science icons: tubes, flasks, dishes, cells, DNA, antibodies and more")


def poster():
    b = f'<rect x="96" y="6" width="228" height="316" rx="10" fill="#fff" stroke="{INK}" stroke-width="3"/>'
    b += f'<path d="M97.5 62V16a8.5 8.5 0 0 1 8.5 -8.5H314a8.5 8.5 0 0 1 8.5 8.5V62z" fill="{LAV}"/>'
    b += f'<rect x="112" y="22" width="150" height="10" rx="5" fill="{PUR}"/><rect x="112" y="40" width="96" height="7" rx="3.5" fill="{LAV2}"/>'
    cols = [108, 180, 252]
    for k, x in enumerate(cols):
        b += f'<rect x="{x}" y="74" width="60" height="8" rx="4" fill="{LAV2}"/>' + _lines(x, 90, (60, 52, 58, 44), 11, 5)
    b += f'<rect x="108" y="142" width="60" height="62" rx="5" fill="{PAPER}" stroke="{LINE}" stroke-width="1.5"/>' + _bars(118, 152, 42, 42, star=False)
    b += f'<rect x="180" y="142" width="60" height="62" rx="5" fill="{PAPER}" stroke="{LINE}" stroke-width="1.5"/>' + f'<circle cx="210" cy="173" r="19" fill="none" stroke="#a9b4ad" stroke-width="3"/><path d="{_arc(210, 173, 19, 10, 110)}" fill="none" stroke="{PUR}" stroke-width="6"/>'
    b += f'<rect x="252" y="142" width="60" height="62" rx="5" fill="{MINT}"/>'
    for k, x in enumerate(cols):
        b += f'<rect x="{x}" y="218" width="60" height="8" rx="4" fill="{LAV2}"/>' + _lines(x, 234, (58, 50, 60, 40, 54), 11, 5)
    b += f'<path d="M108 298H312" stroke="{LINE}" stroke-width="1.5"/>' + _lines(108, 306, (120,), 10, 5)
    b += f'<path d="M72 6V322M66 6h12M66 322h12" stroke="{MUTED}" stroke-width="1.6" stroke-linecap="round"/>' + tx(56, 170, "A0", 15, MUTED, 600, "end")
    return svg(420, 328, b, "A portrait A0 conference poster laid out in three columns")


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
