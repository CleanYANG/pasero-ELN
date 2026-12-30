"""Drawn pictures for the Data page. Checked against the app: one-click figures (assay_studio.py, assay_kinds.py: 13 figure
kinds, recognised by rules, "can also be drawn as…"), statistics from SciPy / statsmodels with Methods and Results text
(statistics_engine.py), journal presets Nature 89 mm / Cell / Science, editable PDF / SVG (figure_engine.py), qPCR quality
flags (qpcr/qc.py: replicate spread > 0.5 cycles and others, flags only inform), Western blot lanes and loading control
(wb_figure.py), colony counting with blue and white counted apart, figures saved to a note's Results and ticked into slides."""
import math
from story_art import tx, svg, _ic, INK, PUR, PURD, LAV, LAV2, MINT, GRN, GRNL, PAPER, MUTED
from slide_art import _lines

ORG, BLU, LINE, AMB, GREY = "#e0862f", "#3d7ebf", "#dfe7e1", "#c98a16", "#9e9e9e"
PRO = ("Pro", "Pro", "Pro")


def _plot(x, y, w, h, big=True, k=1.0):
    """Bars with dots, error bars and significance brackets: control grey, two treated groups. k scales the line weights."""
    sw = (2.6 if big else 1.8) * k
    b = f'<path d="M{x} {y}V{y + h}H{x + w}" fill="none" stroke="{INK}" stroke-width="{sw:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
    groups = [(.86, GREY, (.80, .90, .84, .92)), (.44, PUR, (.38, .50, .42, .47)), (.74, GRN, (.66, .80, .72, .79))]
    bw = w * .2
    cx = []
    for g, (f, col, dots) in enumerate(groups):
        bx = x + w * (.1 + g * .3)
        top = y + h * (1 - f * .78)
        cx.append(bx + bw / 2)
        b += f'<rect x="{bx:.1f}" y="{top:.1f}" width="{bw:.1f}" height="{y + h - top - sw / 2:.1f}" rx="{3 * k:.1f}" fill="{col}" fill-opacity=".28" stroke="{col}" stroke-width="{sw * .8:.1f}"/>'
        b += f'<path d="M{bx + bw / 2:.1f} {top - h * .06:.1f}V{top + h * .06:.1f}M{bx + bw * .3:.1f} {top - h * .06:.1f}h{bw * .4:.1f}M{bx + bw * .3:.1f} {top + h * .06:.1f}h{bw * .4:.1f}" stroke="{INK}" stroke-width="{sw * .7:.1f}" stroke-linecap="round"/>'
        if big:
            for j, d in enumerate(dots):
                b += f'<circle cx="{bx + bw * (.2 + j * .2):.1f}" cy="{y + h * (1 - d * .78):.1f}" r="{5 * k:.1f}" fill="#fff" stroke="{col if col != GREY else INK}" stroke-width="{2 * k:.1f}"/>'
    if big:
        y1, y2 = y + h * .17, y + h * .06
        b += f'<path d="M{cx[0]:.1f} {y1 + 8:.1f}V{y1:.1f}H{cx[1]:.1f}V{y1 + 8:.1f}" fill="none" stroke="{INK}" stroke-width="{sw * .7:.1f}" stroke-linecap="round" stroke-linejoin="round"/>' + tx((cx[0] + cx[1]) / 2, y1 - 3, "**", 19 * k, INK, 700, "middle")
        b += f'<path d="M{cx[0]:.1f} {y2 + 8:.1f}V{y2:.1f}H{cx[2]:.1f}V{y2 + 8:.1f}" fill="none" stroke="{INK}" stroke-width="{sw * .7:.1f}" stroke-linecap="round" stroke-linejoin="round"/>' + tx((cx[0] + cx[2]) / 2, y2 - 5, "ns", 14.5 * k, INK, 500, "middle")
        for g, name in enumerate(("Ctrl", "KD-1", "KD-2")):
            b += tx(cx[g], y + h + 22 * k, name, 15.5 * k, INK, 600, "middle")
    return b


def hero():
    # the table: no frame, just rows
    b = tx(14, 96, "", 19, MUTED, 600, tri=("Group", "分组", "群")) + tx(226, 96, "", 19, MUTED, 600, "end", tri=("Value", "数值", "値"))
    b += f'<path d="M8 112H232" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
    rows = [("Ctrl", "1.02"), ("Ctrl", "0.94"), ("KD-1", "0.41"), ("KD-1", "0.52"), ("KD-2", "0.83"), ("KD-2", "0.90")]
    for k, (g, v) in enumerate(rows):
        yy = 112 + k * 60
        if k:
            b += f'<path d="M8 {yy}H232" stroke="{LINE}" stroke-width="2"/>'
        b += tx(14, yy + 39, g, 23, INK, 500) + tx(226, yy + 39, v, 23, INK, 600, "end")
    b += f'<path d="M8 472H232" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
    b += f'<path d="M254 292H300" stroke="{GRN}" stroke-width="6" stroke-linecap="round"/><path d="M286 276l16 16l-16 16" fill="none" stroke="{GRN}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    # the figure: no frame either
    b += f'<rect x="338" y="4" width="290" height="40" rx="20" fill="{MINT}"/>' + tx(483, 31, "", 17, "#11503f", 600, "middle", tri=("Recognised: group comparison", "认出来了：组间比较", "判定：群間比較"))
    b += _plot(376, 84, 304, 420, k=1.7)
    b += f'<text x="344" y="294" font-size="18" fill="{MUTED}" text-anchor="middle" transform="rotate(-90 344 294)" font-family="DM Sans,sans-serif">Relative expression</text>'
    b += f'<rect x="338" y="566" width="236" height="34" rx="17" fill="#fff" stroke="{LINE}" stroke-width="2"/>' + tx(456, 589, "", 15.5, MUTED, 500, "middle", tri=("Can also be drawn as… ▾", "也可以画成… ▾", "別の図にする… ▾"))
    return svg(690, 606, b, "A pasted table turned into a bar chart with dots, error bars and significance marks")


def _thumb(kind, x, y):
    w, h = 78, 52
    ax = f'<path d="M{x + 8} {y + 6}V{y + h - 6}H{x + w - 6}" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>'
    px, py, pw, ph = x + 12, y + 8, w - 22, h - 16
    if kind == "bar":
        return ax + "".join(f'<rect x="{px + 4 + k * 17}" y="{py + ph * (1 - f)}" width="11" height="{ph * f}" rx="1.5" fill="{c}"/>' for k, (f, c) in enumerate(((.9, GREY), (.5, PUR), (.75, GRN))))
    if kind == "paired":
        out = ax
        for a, c in ((.3, .8), (.45, .9), (.2, .6), (.35, .7)):
            out += f'<path d="M{px + 10} {py + ph * (1 - a)}L{px + pw - 8} {py + ph * (1 - c)}" stroke="{PUR}" stroke-width="1.6"/><circle cx="{px + 10}" cy="{py + ph * (1 - a)}" r="2.6" fill="{INK}"/><circle cx="{px + pw - 8}" cy="{py + ph * (1 - c)}" r="2.6" fill="{PUR}"/>'
        return out
    if kind == "time":
        return ax + f'<path d="M{px} {py + ph * .8}L{px + pw * .33} {py + ph * .55}L{px + pw * .66} {py + ph * .3}L{px + pw} {py + ph * .1}" fill="none" stroke="{PUR}" stroke-width="2"/><path d="M{px} {py + ph * .85}L{px + pw * .33} {py + ph * .75}L{px + pw * .66} {py + ph * .68}L{px + pw} {py + ph * .62}" fill="none" stroke="{GREY}" stroke-width="2"/>'
    if kind == "dose":
        return ax + f'<path d="M{px} {py + ph * .08}C{px + pw * .45} {py + ph * .08} {px + pw * .5} {py + ph * .92} {px + pw} {py + ph * .92}" fill="none" stroke="{GRN}" stroke-width="2.2"/>' + "".join(f'<circle cx="{px + pw * f}" cy="{py + ph * g}" r="2.4" fill="{INK}"/>' for f, g in ((.05, .1), (.3, .16), (.5, .5), (.7, .84), (.95, .9)))
    if kind == "std":
        return ax + f'<path d="M{px} {py + ph * .9}L{px + pw} {py + ph * .1}" stroke="{INK}" stroke-width="1.6"/>' + "".join(f'<circle cx="{px + pw * f}" cy="{py + ph * (1 - f * .8 - .1)}" r="2.6" fill="{INK}"/>' for f in (.1, .35, .6, .9)) + f'<circle cx="{px + pw * .48}" cy="{py + ph * .52}" r="3.4" fill="#fff" stroke="{ORG}" stroke-width="2"/>'
    if kind == "km":
        return ax + f'<path d="M{px} {py + 2}h{pw * .3}v{ph * .2}h{pw * .25}v{ph * .25}h{pw * .25}v{ph * .25}h{pw * .2}" fill="none" stroke="{PUR}" stroke-width="2"/><path d="M{px} {py + 2}h{pw * .55}v{ph * .15}h{pw * .45}" fill="none" stroke="{GREY}" stroke-width="2"/>'
    if kind == "heat":
        cols = [PUR, LAV2, "#fff", MINT, GRN]
        return "".join(f'<rect x="{x + 10 + i * 12}" y="{y + 7 + r * 10}" width="11" height="9" fill="{cols[(i * 2 + r * 3) % 5]}" stroke="#fff" stroke-width=".6"/>' for r in range(4) for i in range(5))
    out = ax  # volcano
    for i in range(22):
        fx = (i * 37 % 100) / 100
        fy = abs(fx - .5) * 1.6 + ((i * 13) % 10) / 60
        col = PUR if fx > .72 and fy > .45 else BLU if fx < .28 and fy > .45 else "#c3ccc6"
        out += f'<circle cx="{px + pw * fx:.1f}" cy="{py + ph * (1 - min(fy, .95)):.1f}" r="2.1" fill="{col}"/>'
    return out


def kinds():
    names = [("bar", ("Groups", "组间比较", "群間比較")), ("paired", ("Paired", "配对前后", "対応あり")), ("time", ("Time course", "时间趋势", "時間経過")), ("dose", ("Dose–response", "剂量反应", "用量反応")),
             ("std", ("Standard curve", "标准曲线", "検量線")), ("km", ("Survival", "生存曲线", "生存曲線")), ("heat", ("Heatmap", "热图", "ヒートマップ")), ("volcano", ("Volcano", "火山图", "ボルケーノ"))]
    b = ""
    for k, (kind, name) in enumerate(names):
        x, y = 4 + (k % 4) * 105, 2 + (k // 4) * 92
        b += f'<g transform="translate({x + 4} {y}) scale(1.18)">{_thumb(kind, 0, 0)}</g>' + tx(x + 50, y + 80, "", 11.5, MUTED, 500, "middle", tri=name)
    b += tx(210, 200, "", 12, MUTED, 500, "middle", tri=("and growth curves, composition, dual luciferase,", "还有生长曲线、组成比例、双荧光素酶、", "ほかに成長曲線・構成比・デュアルルシフェラーゼ・"))
    b += tx(210, 217, "", 12, MUTED, 500, "middle", tri=("correlation and proportions", "相关性、列联表", "相関・分割表"))
    return svg(420, 224, b, "Eight of the thirteen kinds of figure as small thumbnails")


def stats():
    b = tx(8, 20, "One-way ANOVA   F(2, 9) = 11.4   p = 0.003", 14, INK, 600)
    rows = [("Ctrl vs KD-1", "Dunnett", "p = 0.002", "**"), ("Ctrl vs KD-2", "Dunnett", "p = 0.31", "ns")]
    for k, (a, m, p_, s_) in enumerate(rows):
        y = 32 + k * 36
        b += f'<path d="M6 {y}H414" stroke="{LINE}" stroke-width="1.8"/>' + tx(8, y + 24, a, 15, INK, 500) + tx(186, y + 24, m, 13.5, MUTED, 500) + tx(352, y + 24, p_, 15, INK, 600, "end") + tx(410, y + 24, s_, 15, PURD if s_ != "ns" else MUTED, 700, "end")
    b += f'<path d="M6 104H414" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>'
    b += tx(8, 136, "", 12.5, PURD, 700, tri=("Methods, ready to paste", "Methods，可以直接抄", "Methods（そのまま使えます）"))
    for k, line in enumerate(("Groups were compared by one-way ANOVA", "followed by Dunnett's test against the control;", "data are mean ± SEM, n = 4 per group.")):
        b += tx(8, 160 + k * 20, line, 14.5, INK, 500)
    return svg(420, 210, b, "A statistics table with the test used and a Methods sentence written out")


def journal():
    b = _plot(96, 62, 250, 180, big=True, k=.95)
    b += f'<path d="M96 24H346M96 14v20M346 14v20" stroke="{PUR}" stroke-width="2.6" stroke-linecap="round"/>' + f'<rect x="180" y="8" width="82" height="32" rx="16" fill="#fff"/>' + tx(221, 31, "89 mm", 18, PURD, 700, "middle")
    b += f'<path d="M352 262C372 262 384 256 392 244" fill="none" stroke="{PUR}" stroke-width="2" stroke-dasharray="5 4" stroke-linecap="round"/>' + f'<rect x="350" y="210" width="68" height="30" rx="15" fill="{LAV}" stroke="{PUR}" stroke-width="1.8"/>' + tx(384, 231, "7 pt", 15, PURD, 700, "middle")
    x = 22
    for name, on in (("Nature", True), ("Cell Press", False), ("Science", False)):
        wd = 28 + len(name) * 9
        b += f'<rect x="{x}" y="296" width="{wd}" height="34" rx="17" fill="{LAV if on else "#fff"}" stroke="{PUR if on else LINE}" stroke-width="2"/>' + tx(x + wd / 2, 318, name, 14.5, PURD if on else INK, 600 if on else 500, "middle")
        x += wd + 10
    b += tx(x + 6, 318, "PDF · SVG", 13.5, MUTED, 600)
    return svg(430, 336, b, "A figure sized for a journal: 89 mm wide, 7 pt text, with Nature, Cell Press and Science presets")


def qpcr_wb():
    b = ""
    flagged = {(1, 4), (1, 5), (3, 7)}
    for r in range(5):
        for i in range(8):
            x, y = 22 + i * 40, 22 + r * 40
            if (r, i) in flagged:
                b += f'<circle cx="{x}" cy="{y}" r="16" fill="#fff4e0" stroke="{AMB}" stroke-width="2.6"/>' + tx(x, y + 6, "!", 17, "#a9700c", 700, "middle")
            else:
                b += f'<circle cx="{x}" cy="{y}" r="16" fill="{(PUR, GRN, PUR, GRN)[i // 2]}" fill-opacity="{(.85 if i // 2 < 2 else .5) if r < 3 else .22}"/>'
    b += tx(162, 232, "", 13.5, "#7a5208", 600, "middle", tri=("! replicates differ by more than 0.5 cycles", "！技术重复差超过 0.5 个循环", "！技術反復の差が 0.5 サイクル超"))
    wx = 372
    lanes = [.95, .9, .32, .28, .68, .62]
    for i, op in enumerate(lanes):
        x = wx + 6 + i * 50
        hh = 9 + op * 16
        b += f'<rect x="{x}" y="{58 - hh / 2:.1f}" width="38" height="{hh:.1f}" rx="{hh / 2:.1f}" fill="{INK}" fill-opacity="{op}"/>'
        b += f'<rect x="{x - 5}" y="36" width="48" height="44" rx="8" fill="none" stroke="{PUR}" stroke-width="2.2" stroke-dasharray="6 5"/>'
        b += f'<rect x="{x}" y="128" width="38" height="18" rx="9" fill="{INK}" fill-opacity=".82"/>'
    b += tx(wx, 24, "", 13.5, MUTED, 600, tri=("target", "目的蛋白", "目的タンパク質")) + tx(wx, 116, "", 13.5, MUTED, 600, tri=("loading control", "内参", "ローディングコントロール"))
    for k, name in enumerate(("Ctrl", "KD-1", "KD-2")):
        b += f'<path d="M{wx + 4 + k * 100} 164h88" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>' + tx(wx + 48 + k * 100, 186, name, 14.5, INK, 600, "middle")
    b += tx(wx, 232, "", 13.5, INK, 600, tri=("target ÷ loading control", "目的蛋白 ÷ 内参", "目的 ÷ ローディング"))
    for k, (f, col) in enumerate(((.9, GREY), (.36, PUR), (.72, GRN))):
        b += f'<rect x="{wx + 222 + k * 26}" y="{236 - f * 34:.0f}" width="18" height="{f * 34:.0f}" rx="3" fill="{col}"/>'
    return svg(690, 244, b, "qPCR wells with suspicious ones flagged, and Western blot lanes boxed and normalised to the loading control")


def colony():
    cx, cy, r = 150, 132, 116
    b = f'<circle cx="{cx}" cy="{cy}" r="{r + 10}" fill="#fff" stroke="{INK}" stroke-width="2.5"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="#f3ead2" stroke="#c9b98c" stroke-width="2"/>'
    k = 0
    for i in range(64):
        a = i * 2.39996
        rad = r * .93 * math.sqrt((i + .5) / 64)
        x, y = cx + rad * math.cos(a), cy + rad * math.sin(a)
        blue = i % 4 == 1
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{5.2 if blue else 4.6}" fill="{BLU if blue else "#fffdf6"}" stroke="{("#234f80" if blue else "#b9a97c")}" stroke-width="1.2"/>'
        if i in (9, 30, 51):
            b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="none" stroke="{PUR}" stroke-width="2"/>'
    b += f'<rect x="296" y="60" width="116" height="60" rx="14" fill="#e4eef8" stroke="{BLU}" stroke-width="2"/>' + tx(354, 84, "", 12.5, "#285a94", 600, "middle", tri=("blue", "蓝斑", "青")) + tx(354, 108, "16", 22, INK, 700, "middle")
    b += f'<rect x="296" y="132" width="116" height="60" rx="14" fill="#fff" stroke="{LINE}" stroke-width="2"/>' + tx(354, 156, "", 12.5, MUTED, 600, "middle", tri=("white", "白斑", "白")) + tx(354, 180, "48", 22, INK, 700, "middle")
    b += tx(354, 220, "", 12.5, MUTED, 500, "middle", tri=("about 10 s", "约 10 秒", "約 10 秒"))
    return svg(420, 264, b, "A plate of colonies with blue and white counted apart")


def flow():
    def arrow(x, y=104):
        return f'<path d="M{x} {y}h40" stroke="{GRN}" stroke-width="5" stroke-linecap="round"/><path d="M{x + 28} {y - 14}l14 14l-14 14" fill="none" stroke="{GRN}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
    b = _plot(14, 34, 150, 130, big=False, k=1.5)
    b += tx(89, 204, "", 14, MUTED, 600, "middle", tri=("your figure", "出好的图", "できた図"))
    b += arrow(186)
    b += f'<rect x="250" y="20" width="76" height="30" rx="15" fill="#fff" stroke="{LINE}" stroke-width="2"/>' + tx(288, 41, "", 13.5, MUTED, 500, "middle", tri=("Note", "笔记", "ノート"))
    b += f'<rect x="334" y="20" width="96" height="30" rx="15" fill="{LAV}" stroke="{PUR}" stroke-width="2"/>' + tx(382, 41, "", 13.5, PURD, 700, "middle", tri=("Results", "结果", "結果"))
    b += _plot(256, 70, 80, 70, big=False, k=1.1) + _lines(352, 76, (78, 64, 70), 18, 8) + _lines(250, 158, (180, 140), 16, 8)
    b += tx(340, 204, "", 14, MUTED, 600, "middle", tri=("saved in the note", "存在笔记里", "ノートに保存"))
    b += arrow(456)
    b += f'<rect x="520" y="26" width="130" height="12" rx="6" fill="{LAV2}"/>' + _plot(524, 58, 86, 90, big=False, k=1.2) + _lines(626, 66, (58, 46, 52), 20, 8)
    b += tx(604, 204, "", 14, MUTED, 600, "middle", tri=("step 7: slides", "第 7 步：幻灯片", "ステップ 7：スライド"))
    return svg(690, 214, b, "A figure saved to a note's Results, then ticked into a slide")


BIG = ("Paste a table. Get the figure and the statistics.", "贴上表格，图和统计一起出来。", "表を貼るだけで、図も統計も。")
CARDS = [
    ("ps-hero", hero, ("It works out what kind of experiment it is", "先认出这是哪种实验", "どんな実験かを自動で判定"),
     [("By rules, no AI. If it guessed wrong, switch to another kind in one tap", "按规则认，不用 AI。认错了点一下换一种", "ルールで判定、AI 不要。違っていればワンタップで別の図に")]),
    ("ps-pick", kinds, ("Not just bar charts", "不只是柱状图", "棒グラフだけではありません"),
     [("13 kinds, switch in one tap", "13 种图，点一下就换", "13 種類、ワンタップで切り替え", "ps-hl")]),
    ("ps-mix", stats, ("The statistics, written out", "统计方法替你写好", "統計手法まで書き出し"),
     [("t tests, ANOVA and their post-hoc tests, from SciPy and statsmodels. Methods and Results come as sentences", "t 检验、ANOVA 和事后检验，用的是 SciPy、statsmodels。方法和结果直接写成句子", "t 検定・ANOVA・事後検定（SciPy / statsmodels）。Methods と Results を文章で")]),
    ("ps-plate", qpcr_wb, ("qPCR and Western blot", "qPCR 和 Western blot", "qPCR とウェスタンブロット"),
     [("Pro", "Pro", "Pro", "ps-pro"),
      ("qPCR: ΔΔCt with suspicious wells flagged, never dropped for you. Western blot: box the bands, divide by the loading control", "qPCR：算 ΔΔCt，可疑的孔标出来，但不替你删。WB：框出条带，除以内参", "qPCR：ΔΔCt を計算、怪しいウェルは表示するだけで削除しません。WB：バンドを囲み、ローディングで補正")]),
    ("ps-digest", journal, ("Sized for the journal", "按期刊尺寸出图", "投稿サイズで出力"),
     [("Width in mm and text in pt for Nature, Cell Press and Science. Text stays editable in PDF and SVG", "Nature、Cell、Science 的宽度和字号都内置。导出的 PDF、SVG 里文字还能改", "Nature・Cell Press・Science の幅と文字サイズを内蔵。PDF・SVG の文字は編集可能")]),
    ("ps-digest", colony, ("Count colonies from a photo", "拍张照，数菌落", "写真からコロニーを数える"),
     [("Blue and white counted apart. Tap to remove a wrong one or add a missed one, then save it to a note", "蓝白斑分开数。认错的点掉，漏的补上，存进笔记", "青と白を別々にカウント。誤りは消し、漏れは追加して、ノートに保存")]),
    ("ps-plate", flow, ("Saved in Results, ready for your slides", "图存进结果，下一步进幻灯片", "結果に保存、そのままスライドへ"),
     [("Every figure lands in the note's Results. Tick it later and it goes into a slide", "每张图都落在笔记的「结果」里，之后勾一下就进幻灯片", "図はノートの「結果」に。あとで選ぶだけでスライドに入ります")]),
]


def story(t, base=""):
    out = '<div class="ps ps-data">' + t(*BIG, tag="p", cls="ps-big") + '<div class="ps-grid">'
    for cls, draw, title, lines in CARDS:
        cap = t(*title, tag="b") + "".join(t(*ln[:3], cls=ln[3] if len(ln) > 3 else "") for ln in lines)
        out += f'<figure class="ps-card {cls}"><figcaption>{cap}</figcaption><div class="ps-art">{draw()}</div></figure>'
    return out + '</div></div>'
