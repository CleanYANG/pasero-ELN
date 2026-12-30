"""Drawn pictures for the Data page: five cards, one thing in each, purple / green / grey only.
Checked against the app: one-click figures (assay_studio.py, assay_kinds.py: 13 figure kinds, recognised by rules,
"can also be drawn as…"), statistics from SciPy / statsmodels with Methods and Results text (statistics_engine.py), journal
presets Nature 89 mm / Cell / Science and editable PDF / SVG (figure_engine.py), Western blot lanes divided by the loading
control (wb_figure.py), qPCR ΔΔCt with quality flags (qpcr/), colony counting with blue and white counted apart."""
import math
from story_art import tx, svg, INK, PUR, PURD, LAV, LAV2, MINT, GRN, GRNL, PAPER, MUTED

LINE, GREY, SOFT = "#dfe7e1", "#9e9e9e", "#e9efe9"
BLUE, BLUED = "#3d7ebf", "#285a94"   # only for the blue colonies, which really are blue


def hero():
    x, y, w, h = 120, 96, 440, 330
    b = f'<path d="M{x} 40H{x + w}M{x} 28v24M{x + w} 28v24" stroke="{PUR}" stroke-width="3" stroke-linecap="round"/>'
    b += f'<rect x="{x + w / 2 - 54}" y="22" width="108" height="36" rx="18" fill="#fff"/>' + tx(x + w / 2, 48, "89 mm", 22, PURD, 700, "middle")
    b += f'<path d="M{x} {y}V{y + h}H{x + w}" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    for f in (.25, .5, .75, 1.0):
        b += f'<path d="M{x - 10} {y + h * (1 - f * .78):.1f}H{x}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
    groups = [(.86, GREY, INK, (.78, .90, .83, .93), "Ctrl"), (.44, PUR, PUR, (.36, .50, .41, .49), "KD-1"), (.74, GRN, GRN, (.65, .80, .71, .80), "KD-2")]
    bw, cx = 92, []
    for k, (f, col, edge, dots, name) in enumerate(groups):
        bx = x + 38 + k * 136
        top = y + h * (1 - f * .78)
        cx.append(bx + bw / 2)
        b += f'<rect x="{bx}" y="{top:.1f}" width="{bw}" height="{y + h - top - 2:.1f}" rx="5" fill="{col}" fill-opacity=".3" stroke="{col}" stroke-width="3.5"/>'
        b += f'<path d="M{bx + bw / 2} {top - 22:.1f}V{top + 22:.1f}M{bx + bw / 2 - 14} {top - 22:.1f}h28M{bx + bw / 2 - 14} {top + 22:.1f}h28" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
        for j, d in enumerate(dots):
            b += f'<circle cx="{bx + 16 + j * 20}" cy="{y + h * (1 - d * .78):.1f}" r="8" fill="#fff" stroke="{edge}" stroke-width="3"/>'
        b += tx(bx + bw / 2, y + h + 34, name, 22, INK, 600, "middle")
    y1, y2 = y + 52, y + 4
    b += f'<path d="M{cx[0]} {y1 + 12}V{y1}H{cx[1]}V{y1 + 12}" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>' + tx((cx[0] + cx[1]) / 2, y1 - 2, "**", 30, INK, 700, "middle")
    b += f'<path d="M{cx[0]} {y2 + 12}V{y2}H{cx[2]}V{y2 + 12}" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>' + tx((cx[0] + cx[2]) / 2, y2 - 8, "ns", 21, INK, 500, "middle")
    b += f'<text x="62" y="{y + h / 2}" font-size="20" fill="{MUTED}" text-anchor="middle" transform="rotate(-90 62 {y + h / 2})" font-family="DM Sans,sans-serif">Relative expression</text>'
    b += f'<path d="M96 {y + h * .22:.1f}C70 {y + h * .22:.1f} 52 {y + h * .12:.1f} 44 {y + 6}" fill="none" stroke="{PUR}" stroke-width="2.5" stroke-dasharray="6 5" stroke-linecap="round"/>'
    b += f'<rect x="6" y="{y - 36}" width="76" height="36" rx="18" fill="{LAV}" stroke="{PUR}" stroke-width="2"/>' + tx(44, y - 11, "7 pt", 19, PURD, 700, "middle")
    return svg(600, 476, b, "A publication bar chart with dots, error bars and significance marks, 89 mm wide with 7 pt text")


def _thumb(kind, x, y, w, h):
    s = 3.2
    ax = f'<path d="M{x} {y}V{y + h}H{x + w}" fill="none" stroke="{INK}" stroke-width="{s}" stroke-linecap="round" stroke-linejoin="round"/>'
    px, py, pw, ph = x + 12, y + 6, w - 22, h - 18
    if kind == "dose":
        return ax + f'<path d="M{px} {py + ph * .08}C{px + pw * .45} {py + ph * .08} {px + pw * .5} {py + ph * .92} {px + pw} {py + ph * .92}" fill="none" stroke="{GRN}" stroke-width="4.5" stroke-linecap="round"/>' + "".join(f'<circle cx="{px + pw * f}" cy="{py + ph * g}" r="5.5" fill="#fff" stroke="{INK}" stroke-width="2.6"/>' for f, g in ((.04, .09), (.3, .17), (.5, .5), (.7, .83), (.96, .91)))
    if kind == "km":
        return ax + f'<path d="M{px} {py + 4}h{pw * .28}v{ph * .2}h{pw * .24}v{ph * .25}h{pw * .24}v{ph * .25}h{pw * .24}" fill="none" stroke="{PUR}" stroke-width="4.5" stroke-linejoin="round" stroke-linecap="round"/><path d="M{px} {py + 4}h{pw * .55}v{ph * .16}h{pw * .45}" fill="none" stroke="{GREY}" stroke-width="4.5" stroke-linejoin="round" stroke-linecap="round"/>'
    if kind == "heat":
        cols = [PUR, LAV2, "#fff", MINT, GRN]
        cw, ch = (w - 4) / 5, (h - 2) / 4
        return "".join(f'<rect x="{x + 2 + i * cw:.1f}" y="{y + r * ch:.1f}" width="{cw - 3:.1f}" height="{ch - 3:.1f}" rx="4" fill="{cols[(i * 2 + r * 3) % 5]}" stroke="{LINE}" stroke-width="1.2"/>' for r in range(4) for i in range(5))
    out = ax  # volcano
    for i in range(26):
        fx = (i * 37 % 100) / 100
        fy = abs(fx - .5) * 1.6 + ((i * 13) % 10) / 60
        col = PUR if fx > .7 and fy > .45 else GRN if fx < .3 and fy > .45 else "#c3ccc6"
        out += f'<circle cx="{px + pw * fx:.1f}" cy="{py + ph * (1 - min(fy, .95)):.1f}" r="4.6" fill="{col}"/>'
    return out


def kinds():
    names = [("dose", ("Dose–response", "剂量反应", "用量反応")), ("km", ("Survival", "生存曲线", "生存曲線")), ("heat", ("Heatmap", "热图", "ヒートマップ")), ("volcano", ("Volcano", "火山图", "ボルケーノ"))]
    b = ""
    for k, (kind, name) in enumerate(names):
        x, y = 6 + (k % 2) * 208, 4 + (k // 2) * 150
        b += f'<rect x="{x}" y="{y}" width="200" height="142" rx="16" fill="#fff" stroke="{LINE}" stroke-width="2"/>' + _thumb(kind, x + 30, y + 16, 140, 84) + tx(x + 100, y + 128, "", 14.5, INK, 600, "middle", tri=name)
    return svg(420, 300, b, "Four of the thirteen kinds of figure: dose–response, survival, heatmap and volcano plot")


def stats():
    b = f'<rect x="6" y="6" width="408" height="188" rx="18" fill="{PAPER}"/>'
    b += f'<path d="M30 38c-8 4 -12 10 -12 20h12v-12h-5c0 -4 2 -6 5 -8zM54 38c-8 4 -12 10 -12 20h12v-12h-5c0 -4 2 -6 5 -8z" fill="{PUR}" fill-opacity=".45"/>'
    for k, line in enumerate(("Groups were compared by", "one-way ANOVA followed by", "Dunnett's test against the", "control (mean ± SEM, n = 4).")):
        b += tx(30, 92 + k * 27, line, 20, INK, 500)
    return svg(420, 200, b, "A Methods sentence written out, ready to paste into a paper")


def wb():
    b = f'<rect x="6" y="6" width="668" height="220" rx="18" fill="{SOFT}" stroke="{INK}" stroke-width="3"/>'
    lanes = [.95, .9, .32, .28, .68, .62]
    for i, op in enumerate(lanes):
        x = 150 + i * 84
        hh = 10 + op * 20
        b += f'<rect x="{x}" y="{74 - hh / 2:.1f}" width="60" height="{hh:.1f}" rx="{hh / 2:.1f}" fill="{INK}" fill-opacity="{op}"/>'
        b += f'<rect x="{x - 8}" y="46" width="76" height="56" rx="10" fill="none" stroke="{PUR}" stroke-width="3" stroke-dasharray="8 6"/>'
        b += f'<rect x="{x}" y="156" width="60" height="22" rx="11" fill="{INK}" fill-opacity=".82"/>'
    b += tx(30, 80, "", 16, INK, 600, tri=("target", "目的蛋白", "目的")) + tx(30, 173, "", 16, INK, 600, tri=("loading", "内参", "内部標準"))
    for k, name in enumerate(("Ctrl", "KD-1", "KD-2")):
        b += tx(150 + k * 168 + 72, 262, name, 18, INK, 600, "middle")
        b += f'<path d="M{150 + k * 168 - 4} 238H{150 + k * 168 + 148}" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>'
    return svg(680, 274, b, "Western blot lanes: target bands boxed, loading control below, three groups")


def colony():
    cx, cy, r = 150, 150, 132
    b = f'<circle cx="{cx}" cy="{cy}" r="{r + 12}" fill="#fff" stroke="{INK}" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="{SOFT}" stroke="#c9d3cc" stroke-width="2"/>'
    for i in range(48):
        a = i * 2.39996
        rad = r * .9 * math.sqrt((i + .5) / 48)
        x, y = cx + rad * math.cos(a), cy + rad * math.sin(a)
        blue = i % 4 == 1
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{8 if blue else 7}" fill="{BLUE if blue else "#fff"}" stroke="{BLUED if blue else "#9aa9a0"}" stroke-width="2"/>'
    b += f'<circle cx="340" cy="92" r="13" fill="{BLUE}" stroke="{BLUED}" stroke-width="2"/>' + tx(364, 104, "12", 36, INK, 700) + tx(326, 132, "", 15, MUTED, 600, tri=("blue", "蓝斑", "青"))
    b += f'<circle cx="340" cy="188" r="13" fill="#fff" stroke="#9aa9a0" stroke-width="2.5"/>' + tx(364, 200, "36", 36, INK, 700) + tx(326, 228, "", 15, MUTED, 600, tri=("white", "白斑", "白"))
    return svg(430, 300, b, "A plate of colonies with the two kinds counted apart")


BIG = ("Paste a table. Get the figure and the statistics.", "贴上表格，图和统计一起出来。", "表を貼るだけで、図も統計も。")
CARDS = [
    ("ps-hero", hero, ("A figure you could submit", "出来就是能投稿的图", "そのまま投稿できる図"),
     [("Pasero works out what kind of experiment the table is, by rules, no AI. Widths and text sizes for Nature, Cell Press and Science are built in; PDF and SVG keep the text editable", "按规则认出这张表是哪种实验，不用 AI。Nature、Cell、Science 的宽度和字号都内置，导出的 PDF、SVG 文字还能改", "表から実験の種類をルールで判定、AI 不要。Nature・Cell Press・Science の幅と文字サイズを内蔵。PDF・SVG の文字は編集可能")]),
    ("ps-pick", kinds, ("Not just bar charts", "不只是柱状图", "棒グラフだけではありません"),
     [("13 kinds, switch in one tap", "13 种图，点一下就换", "13 種類、ワンタップで切り替え", "ps-hl")]),
    ("ps-mix", stats, ("The statistics, written out", "统计方法替你写好", "統計手法まで書き出し"),
     [("t tests, ANOVA and post-hoc tests from SciPy and statsmodels, as a sentence you can paste", "t 检验、ANOVA 和事后检验，用 SciPy、statsmodels 算，写成能直接抄的句子", "t 検定・ANOVA・事後検定（SciPy / statsmodels）を、そのまま使える文章で")]),
    ("ps-plate", wb, ("Western blot and qPCR", "Western blot 和 qPCR", "ウェスタンブロットと qPCR"),
     [("Pro", "Pro", "Pro", "ps-pro"),
      ("Box the bands and divide by the loading control. qPCR gets ΔΔCt, with suspicious wells flagged but never dropped for you", "框出条带，除以内参。qPCR 算 ΔΔCt，可疑的孔标出来，但不替你删", "バンドを囲み、内部標準で補正。qPCR は ΔΔCt を計算、怪しいウェルは表示するだけで削除しません")]),
    ("ps-digest", colony, ("Count colonies from a photo", "拍张照，数菌落", "写真からコロニーを数える"),
     [("Blue and white counted apart in about 10 seconds. Fix any it got wrong, then save to a note", "蓝白斑分开数，大约 10 秒。认错的改掉，存进笔记", "青と白を別々に、約 10 秒で。誤りを直してノートに保存")]),
]


def story(t, base=""):
    out = '<div class="ps ps-data">' + t(*BIG, tag="p", cls="ps-big") + '<div class="ps-grid">'
    for cls, draw, title, lines in CARDS:
        cap = t(*title, tag="b") + "".join(t(*ln[:3], cls=ln[3] if len(ln) > 3 else "") for ln in lines)
        out += f'<figure class="ps-card {cls}"><figcaption>{cap}</figcaption><div class="ps-art">{draw()}</div></figure>'
    return out + '</div></div>'
