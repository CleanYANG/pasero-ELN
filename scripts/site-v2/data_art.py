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


def _plot(x, y, w, h, big=True):
    """Bars with dots, error bars and significance brackets: control grey, two treated groups."""
    b = f'<path d="M{x} {y}V{y + h}H{x + w}" fill="none" stroke="{INK}" stroke-width="{2.2 if big else 1.6}" stroke-linecap="round"/>'
    groups = [(.86, GREY, (.80, .90, .84, .92)), (.44, PUR, (.38, .50, .42, .47)), (.74, GRN, (.66, .80, .72, .79))]
    bw = w * .2
    cx = []
    for k, (f, col, dots) in enumerate(groups):
        bx = x + w * (.1 + k * .3)
        top = y + h * (1 - f * .78)
        cx.append(bx + bw / 2)
        b += f'<rect x="{bx:.1f}" y="{top:.1f}" width="{bw:.1f}" height="{y + h - top - 1:.1f}" rx="2" fill="{col}" fill-opacity=".28" stroke="{col}" stroke-width="{1.8 if big else 1.2}"/>'
        b += f'<path d="M{bx + bw / 2:.1f} {top - h * .06:.1f}V{top + h * .06:.1f}M{bx + bw * .3:.1f} {top - h * .06:.1f}h{bw * .4:.1f}M{bx + bw * .3:.1f} {top + h * .06:.1f}h{bw * .4:.1f}" stroke="{INK}" stroke-width="{1.5 if big else 1}"/>'
        if big:
            for j, d in enumerate(dots):
                b += f'<circle cx="{bx + bw * (.24 + j * .17):.1f}" cy="{y + h * (1 - d * .78):.1f}" r="3.6" fill="#fff" stroke="{col if col != GREY else INK}" stroke-width="1.6"/>'
    if big:
        y1, y2 = y + h * .17, y + h * .06
        b += f'<path d="M{cx[0]:.1f} {y1 + 6:.1f}V{y1:.1f}H{cx[1]:.1f}V{y1 + 6:.1f}" fill="none" stroke="{INK}" stroke-width="1.4"/>' + tx((cx[0] + cx[1]) / 2, y1 - 3, "**", 14, INK, 700, "middle")
        b += f'<path d="M{cx[0]:.1f} {y2 + 6:.1f}V{y2:.1f}H{cx[2]:.1f}V{y2 + 6:.1f}" fill="none" stroke="{INK}" stroke-width="1.4"/>' + tx((cx[0] + cx[2]) / 2, y2 - 4, "ns", 11.5, INK, 500, "middle")
        for k, name in enumerate(("Ctrl", "KD-1", "KD-2")):
            b += tx(cx[k], y + h + 18, name, 12.5, INK, 500, "middle")
    return b


def hero():
    b = f'<rect x="10" y="70" width="196" height="238" rx="12" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
    b += f'<path d="M11.5 104V82a10.5 10.5 0 0 1 10.5 -10.5H194a10.5 10.5 0 0 1 10.5 10.5V104z" fill="{PAPER}"/>'
    b += tx(26, 93, "", 12.5, MUTED, 600, tri=("Group", "分组", "群")) + tx(190, 93, "", 12.5, MUTED, 600, "end", tri=("Value", "数值", "値"))
    rows = [("Ctrl", "1.02"), ("Ctrl", "0.94"), ("KD-1", "0.41"), ("KD-1", "0.52"), ("KD-2", "0.83"), ("KD-2", "0.90")]
    for k, (g, v) in enumerate(rows):
        yy = 104 + k * 34
        b += f'<path d="M11 {yy}H205" stroke="{LINE}" stroke-width="1.5"/>' + tx(26, yy + 22, g, 14, INK, 500) + tx(190, yy + 22, v, 14, INK, 600, "end")
    b += f'<path d="M226 190H268" stroke="{GRN}" stroke-width="4" stroke-linecap="round"/><path d="M258 178l12 12l-12 12" fill="none" stroke="{GRN}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    b += f'<rect x="290" y="6" width="340" height="404" rx="16" fill="#fff" stroke="{INK}" stroke-width="3"/>'
    b += f'<rect x="306" y="20" width="206" height="30" rx="15" fill="{MINT}"/>' + tx(409, 40, "", 13, "#11503f", 600, "middle", tri=("Recognised: group comparison", "认出来了：组间比较", "判定：群間比較"))
    b += _plot(352, 84, 250, 262)
    b += f'<text x="322" y="215" font-size="12" fill="{MUTED}" text-anchor="middle" transform="rotate(-90 322 215)" font-family="DM Sans,sans-serif">Relative expression</text>'
    b += f'<rect x="306" y="372" width="170" height="26" rx="13" fill="#fff" stroke="{LINE}" stroke-width="1.8"/>' + tx(391, 390, "", 12, MUTED, 500, "middle", tri=("Can also be drawn as… ▾", "也可以画成… ▾", "別の図にする… ▾"))
    return svg(640, 416, b, "A pasted table turned into a bar chart with dots, error bars and significance marks")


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
        x, y = 6 + (k % 4) * 103, 4 + (k // 4) * 96
        b += f'<rect x="{x}" y="{y}" width="95" height="88" rx="12" fill="#fff" stroke="{LINE}" stroke-width="1.8"/>' + _thumb(kind, x + 8, y + 4) + tx(x + 47.5, y + 78, "", 11, MUTED, 500, "middle", tri=name)
    b += tx(210, 212, "", 12.5, MUTED, 500, "middle", tri=("and growth curves, composition, dual luciferase, correlation, proportions", "还有生长曲线、组成比例、双荧光素酶、相关性、列联表", "ほかに成長曲線・構成比・デュアルルシフェラーゼ・相関・分割表"))
    return svg(420, 220, b, "Eight of the thirteen kinds of figure as small thumbnails")


def stats():
    b = tx(12, 20, "One-way ANOVA   F(2, 9) = 11.4   p = 0.003", 13.5, INK, 600)
    rows = [("Ctrl vs KD-1", "Dunnett", "p = 0.002", "**"), ("Ctrl vs KD-2", "Dunnett", "p = 0.31", "ns")]
    for k, (a, m, p_, s) in enumerate(rows):
        y = 32 + k * 34
        b += f'<path d="M10 {y}H410" stroke="{LINE}" stroke-width="1.5"/>' + tx(14, y + 23, a, 14, INK, 500) + tx(190, y + 23, m, 13, MUTED, 500) + tx(350, y + 23, p_, 14, INK, 600, "end") + tx(402, y + 23, s, 14, PURD if s != "ns" else MUTED, 700, "end")
    b += f'<path d="M10 100H410" stroke="{INK}" stroke-width="2"/>'
    b += f'<rect x="6" y="116" width="408" height="92" rx="14" fill="{PAPER}" stroke="{LINE}" stroke-width="1.5"/>' + tx(22, 140, "", 11.5, PURD, 700, tri=("Methods, ready to paste", "Methods，可以直接抄", "Methods（そのまま使えます）"))
    for k, line in enumerate(("Groups were compared by one-way ANOVA", "followed by Dunnett's test against the control;", "data are mean ± SEM, n = 4 per group.")):
        b += tx(22, 160 + k * 18, line, 13, INK, 500)
    return svg(420, 214, b, "A statistics table with the test used and a Methods sentence written out")


def journal():
    b = f'<rect x="96" y="44" width="228" height="170" rx="6" fill="#fff" stroke="{INK}" stroke-width="2.5"/>' + _plot(140, 66, 160, 116, big=False)
    b += f'<path d="M96 22H324M96 14v16M324 14v16" stroke="{PUR}" stroke-width="2.2" stroke-linecap="round"/>' + f'<rect x="176" y="8" width="68" height="26" rx="13" fill="#fff"/>' + tx(210, 27, "89 mm", 15, PURD, 700, "middle")
    b += tx(120, 206, "Ctrl   KD-1   KD-2", 9, INK, 500) + f'<path d="M232 202C262 202 276 212 300 232" fill="none" stroke="{PUR}" stroke-width="1.8" stroke-dasharray="4 3"/>' + f'<rect x="296" y="222" width="72" height="26" rx="13" fill="{LAV}" stroke="{PUR}" stroke-width="1.5"/>' + tx(332, 240, "7 pt", 13.5, PURD, 700, "middle")
    x = 30
    for k, (name, on) in enumerate((("Nature", True), ("Cell Press", False), ("Science", False))):
        wd = 26 + len(name) * 8.6
        b += f'<rect x="{x}" y="266" width="{wd}" height="32" rx="16" fill="{LAV if on else "#fff"}" stroke="{PUR if on else LINE}" stroke-width="2"/>' + tx(x + wd / 2, 287, name, 13.5, PURD if on else INK, 600 if on else 500, "middle")
        x += wd + 10
    b += tx(x + 8, 287, "PDF · SVG", 13, MUTED, 600)
    return svg(420, 304, b, "A figure sized for a journal: 89 mm wide, 7 pt text, with Nature, Cell Press and Science presets")


def qpcr_wb():
    b = f'<rect x="6" y="6" width="318" height="212" rx="14" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>'
    flagged = {(1, 4), (1, 5), (3, 7)}
    for r in range(5):
        for i in range(8):
            x, y = 32 + i * 37, 34 + r * 36
            if (r, i) in flagged:
                b += f'<circle cx="{x}" cy="{y}" r="13" fill="#fff4e0" stroke="{AMB}" stroke-width="2.4"/>' + tx(x, y + 5, "!", 14, "#a9700c", 700, "middle")
            else:
                b += f'<circle cx="{x}" cy="{y}" r="13" fill="{(PUR, GRN, ORG, BLU)[i // 2]}" fill-opacity="{.85 if r < 3 else .35}"/>'
    b += f'<rect x="20" y="232" width="290" height="30" rx="15" fill="#fff4e0" stroke="{AMB}" stroke-width="1.6"/>' + tx(165, 252, "", 12.5, "#7a5208", 600, "middle", tri=("replicates differ by more than 0.5 cycles", "技术重复差超过 0.5 个循环", "技術反復の差が 0.5 サイクル超"))
    wx = 356
    b += f'<rect x="{wx}" y="6" width="318" height="150" rx="14" fill="#f1efe9" stroke="{INK}" stroke-width="2.2"/>'
    widths = [(30, .95), (30, .9), (30, .35), (30, .3), (30, .7), (30, .65)]
    for i, (w_, op) in enumerate(widths):
        x = wx + 26 + i * 48
        b += f'<rect x="{x}" y="38" width="34" height="{6 + op * 12:.0f}" rx="5" fill="{INK}" fill-opacity="{op}"/><rect x="{x}" y="104" width="34" height="14" rx="5" fill="{INK}" fill-opacity=".8"/>'
        b += f'<rect x="{x - 5}" y="30" width="44" height="32" rx="6" fill="none" stroke="{PUR}" stroke-width="1.8" stroke-dasharray="5 4"/>'
    b += tx(wx + 12, 24, "", 11.5, MUTED, 600, tri=("target", "目的蛋白", "目的タンパク質")) + tx(wx + 12, 96, "", 11.5, MUTED, 600, tri=("loading control", "内参", "ローディングコントロール"))
    for k, name in enumerate(("Ctrl", "KD-1", "KD-2")):
        b += tx(wx + 26 + k * 96 + 41, 144, name, 12, INK, 500, "middle")
    b += f'<rect x="{wx + 14}" y="172" width="290" height="46" rx="12" fill="#fff" stroke="{LINE}" stroke-width="1.8"/>' + tx(wx + 30, 201, "", 13.5, INK, 600, tri=("target ÷ loading control", "目的蛋白 ÷ 内参", "目的 ÷ ローディング"))
    for k, (f, col) in enumerate(((.9, GREY), (.36, PUR), (.72, GRN))):
        b += f'<rect x="{wx + 216 + k * 26}" y="{212 - f * 32:.0f}" width="16" height="{f * 32:.0f}" rx="2" fill="{col}"/>'
    b += tx(wx + 159, 252, "Western blot", 12.5, MUTED, 600, "middle")
    return svg(680, 268, b, "A qPCR plate with suspicious wells flagged, and Western blot lanes boxed and normalised to the loading control")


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
    b = f'<rect x="6" y="30" width="150" height="130" rx="12" fill="#fff" stroke="{INK}" stroke-width="2.5"/>' + _plot(40, 50, 96, 82, big=False)
    b += tx(81, 184, "", 13, MUTED, 600, "middle", tri=("your figure", "出好的图", "できた図"))
    def arrow(x):
        return f'<path d="M{x} 95h36" stroke="{GRN}" stroke-width="4" stroke-linecap="round"/><path d="M{x + 26} 83l12 12l-12 12" fill="none" stroke="{GRN}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    b += arrow(172)
    b += f'<rect x="228" y="10" width="190" height="170" rx="12" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
    b += f'<rect x="240" y="22" width="70" height="26" rx="13" fill="#fff" stroke="{LINE}" stroke-width="1.8"/>' + tx(275, 40, "", 12, MUTED, 500, "middle", tri=("Note", "笔记", "ノート"))
    b += f'<rect x="318" y="22" width="88" height="26" rx="13" fill="{LAV}" stroke="{PUR}" stroke-width="1.8"/>' + tx(362, 40, "", 12, PURD, 700, "middle", tri=("Results", "结果", "結果"))
    b += f'<rect x="244" y="62" width="74" height="60" rx="6" fill="{PAPER}" stroke="{LINE}" stroke-width="1.5"/>' + _plot(256, 70, 52, 40, big=False) + _lines(330, 70, (72, 60, 66), 14, 6) + _lines(244, 136, (150, 120), 14, 6)
    b += tx(323, 204, "", 13, MUTED, 600, "middle", tri=("saved in the note", "存在笔记里", "ノートに保存"))
    b += arrow(434)
    b += f'<rect x="490" y="30" width="184" height="130" rx="12" fill="#fff" stroke="{INK}" stroke-width="2.5"/><rect x="504" y="44" width="110" height="9" rx="4.5" fill="{LAV2}"/>' + _plot(512, 70, 70, 66, big=False) + _lines(600, 78, (60, 48, 54), 16, 6)
    b += tx(582, 184, "", 13, MUTED, 600, "middle", tri=("step 7: slides", "第 7 步：幻灯片", "ステップ 7：スライド"))
    return svg(680, 212, b, "A figure saved to a note's Results, then ticked into a slide")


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
