"""生成推荐页 v2 和详情页草图（.dc.html）。封面全是手画的 SVG，不用截图。"""
INK, MUTED, BG = "#14241f", "#56655d", "#f1f4f0"
PUR, PUR2, PURD, LAV, LAV2 = "#7658b0", "#8466bd", "#4c3c78", "#efe7fa", "#e3d5f7"
GRN, MINT, GRNL, DARK = "#16876c", "#e3f1ea", "#78d2aa", "#13241d"
FONT = "'DM Sans','PingFang SC','Noto Sans SC','Microsoft YaHei',sans-serif"
S = f'stroke="{INK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"'


def svg(body, bg, label, w=180, h=135, style="display: block; width: 100%; height: auto"):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" style="{style}">'
            f'<rect width="{w}" height="{h}" fill="{bg}"></rect>{body}</svg>')


# ---------------------------------------------------------------- 封面插画（180×135）
def c_box():
    cells = ""
    for j in range(5):
        for i in range(5):
            on = (i, j) == (3, 1)
            cells += (f'<circle cx="{52 + 17 * i}" cy="{36 + 17 * j}" r="6" fill="{PUR if on else "#ffffff"}" '
                      f'stroke="{PUR if on else "#c9b8e6"}" stroke-width="2"></circle>')
    tube = (f'<g transform="translate(150 34) rotate(14)"><path d="M-8 0H8V46A8 8 0 0 1 -8 46Z" fill="#ffffff" {S}></path>'
            f'<path d="M-6.5 26H6.5V46A6.5 6.5 0 0 1 -6.5 46Z" fill="{PUR}"></path><path d="M-11 0H11" fill="none" {S}></path></g>')
    return f'<rect x="36" y="20" width="96" height="96" rx="10" fill="#ffffff" {S}></rect>{cells}{tube}'


def c_gel():
    lanes = ""
    xs = [52, 76, 100, 124]
    ladder = [36, 48, 60, 72, 84, 96]
    for y in ladder:
        lanes += f'<rect x="{xs[0] - 8}" y="{y}" width="16" height="3.5" rx="1.5" fill="#9fb0a7"></rect>'
    for x, ys in zip(xs[1:], ([54], [54, 80], [66])):
        for y in ys:
            lanes += f'<rect x="{x - 8}" y="{y}" width="16" height="5" rx="2" fill="{PUR}"></rect>'
    wells = "".join(f'<rect x="{x - 8}" y="24" width="16" height="5" rx="1.5" fill="{INK}"></rect>' for x in xs)
    return f'<rect x="34" y="16" width="112" height="100" rx="8" fill="#ffffff" {S}></rect>{wells}{lanes}'


def c_seq():
    peaks = ""
    pts = [(30, PUR), (48, GRN), (66, PUR2), (84, GRN), (102, PUR), (120, GRN), (138, PUR2), (156, GRN)]
    for k, (x, c) in enumerate(pts):
        hgt = 38 + (k * 13) % 22
        peaks += f'<path d="M{x - 13} 92 Q{x} {92 - hgt * 2} {x + 13} 92" fill="none" stroke="{c}" stroke-width="3"></path>'
    letters = "".join(f'<text x="{x}" y="114" text-anchor="middle" font-size="13" font-weight="700" fill="{INK}" '
                      f'font-family="DM Sans,sans-serif">{ch}</text>' for (x, _), ch in zip(pts, "ATGCATGC"))
    mark = f'<rect x="76" y="102" width="16" height="17" rx="4" fill="none" stroke="{PUR}" stroke-width="2.5"></rect>'
    return f'<path d="M14 92H166" fill="none" {S}></path>{peaks}{letters}{mark}'


def c_plate():
    wells = ""
    for j in range(4):
        for i in range(6):
            on = j < 2 and i < 3
            wells += (f'<circle cx="{43 + 19 * i}" cy="{40 + 19 * j}" r="7.5" fill="{PUR if on else "#ffffff"}" '
                      f'stroke="{PUR if on else "#a9c3b2"}" stroke-width="2"></circle>')
    return f'<rect x="26" y="24" width="128" height="88" rx="10" fill="#ffffff" {S}></rect>{wells}'


def c_bars():
    b = ""
    for x, hgt, c in ((54, 44, "#b9a6dc"), (82, 70, PUR), (110, 30, GRNL), (138, 58, GRN)):
        b += (f'<rect x="{x - 10}" y="{106 - hgt}" width="20" height="{hgt}" rx="3" fill="{c}"></rect>'
              f'<path d="M{x} {106 - hgt - 10}V{106 - hgt} M{x - 5} {106 - hgt - 10}H{x + 5}" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"></path>')
    star = f'<text x="82" y="26" text-anchor="middle" font-size="22" font-weight="700" fill="{INK}">*</text>'
    brace = f'<path d="M54 46V36H82" fill="none" stroke="{INK}" stroke-width="2"></path>'
    return f'<path d="M30 20V106H158" fill="none" {S}></path>{b}{brace}{star}'


def c_slide():
    return (f'<rect x="28" y="18" width="124" height="80" rx="6" fill="#ffffff" {S}></rect>'
            f'<rect x="40" y="30" width="56" height="7" rx="3.5" fill="{INK}"></rect>'
            f'<rect x="40" y="44" width="36" height="5" rx="2.5" fill="#a9c3b2"></rect>'
            f'<rect x="104" y="58" width="10" height="28" rx="2" fill="{PUR}"></rect>'
            f'<rect x="118" y="46" width="10" height="40" rx="2" fill="{GRN}"></rect>'
            f'<rect x="132" y="66" width="10" height="20" rx="2" fill="#b9a6dc"></rect>'
            f'<rect x="40" y="58" width="50" height="5" rx="2.5" fill="#c9d5ce"></rect>'
            f'<rect x="40" y="70" width="42" height="5" rx="2.5" fill="#c9d5ce"></rect>'
            f'<path d="M90 98V116 M74 118H106" fill="none" {S}></path>')


def c_protocol():
    rows = ""
    for k in range(4):
        y = 34 + k * 20
        done = k < 2
        rows += (f'<circle cx="62" cy="{y}" r="6.5" fill="{GRN if done else "#ffffff"}" {S}></circle>'
                 + (f'<path d="M58.5 {y}l2.6 2.6l4.4 -5" fill="none" stroke="#ffffff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"></path>' if done else "")
                 + f'<rect x="76" y="{y - 3}" width="{(50, 40, 46, 34)[k]}" height="6" rx="3" fill="{INK if k == 2 else "#c9d5ce"}"></rect>')
    return (f'<rect x="44" y="14" width="92" height="108" rx="8" fill="#ffffff" {S}></rect>' + rows
            + f'<rect x="112" y="84" width="44" height="26" rx="6" fill="{PUR}" {S}></rect>'
            + f'<text x="134" y="101" text-anchor="middle" font-size="10" font-weight="700" fill="#ffffff" font-family="DM Sans,sans-serif">A1</text>')


def c_plasmid():
    import math
    def arc(a0, a1, r, c, w=9):
        x0, y0 = 90 + r * math.cos(math.radians(a0)), 67 + r * math.sin(math.radians(a0))
        x1, y1 = 90 + r * math.cos(math.radians(a1)), 67 + r * math.sin(math.radians(a1))
        return (f'<path d="M{x0:.1f} {y0:.1f}A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}" fill="none" stroke="{c}" '
                f'stroke-width="{w}" stroke-linecap="round"></path>')
    return (f'<circle cx="90" cy="67" r="42" fill="none" stroke="{INK}" stroke-width="3"></circle>'
            + arc(-80, -20, 42, PUR) + arc(10, 70, 42, GRN) + arc(110, 160, 42, "#b9a6dc") + arc(190, 235, 42, GRNL)
            + f'<text x="90" y="64" text-anchor="middle" font-size="12" font-weight="700" fill="{INK}" font-family="DM Sans,sans-serif">pGL3</text>'
            + f'<text x="90" y="80" text-anchor="middle" font-size="10" fill="{MUTED}" font-family="DM Sans,sans-serif">4818 bp</text>')


def c_bench():
    return (f'<rect x="64" y="14" width="52" height="96" rx="10" fill="#ffffff" {S}></rect>'
            f'<rect x="83" y="40" width="14" height="24" rx="7" fill="{PUR}"></rect>'
            f'<path d="M77 58a13 13 0 0 0 26 0 M90 71V78" fill="none" {S}></path>'
            f'<path d="M128 46q8 14 0 28 M138 38q14 22 0 44" fill="none" stroke="{GRN}" stroke-width="3" stroke-linecap="round"></path>'
            f'<path d="M52 46q-8 14 0 28 M42 38q-14 22 0 44" fill="none" stroke="{GRN}" stroke-width="3" stroke-linecap="round"></path>')


CARDS = [
    (1, "找材料做实验", "材料库", "质粒、引物、细胞放在哪个盒子，搜名字就到", c_box, LAV, "冻存盒，一格亮着，旁边一管样品"),
    (2, "做酶切跑PCR", "酶切和 PCR", "先看虚拟胶，反应体系自动算好", c_gel, MINT, "一块胶，左边 marker，右边几条带"),
    (3, "做测序", "测序比对", "拖进测序文件，和你的质粒逐个碱基比", c_seq, LAV, "测序峰图，一个碱基被框出来"),
    (4, "做细胞实验", "细胞库", "传代、冻存有记录，转染配料算好", c_plate, MINT, "24 孔板，6 个孔选中"),
    (5, "收集细胞处理数据", "数据分析", "贴上表格就出图，统计方法也写好", c_bars, LAV, "带误差线和显著性星号的柱状图"),
    (6, "做组会ppt", "幻灯片", "勾几条笔记，结果自动排成 PPT", c_slide, MINT, "一张放着柱状图的幻灯片"),
    (7, "做机制图，写论文", "作图画布", "质粒图、基因图和图标，拼成一张图", c_plasmid, LAV, "一张质粒图，四段元件"),
]

NUM = (f'position: absolute; left: -8px; top: -8px; width: 56px; height: 56px; border-radius: 50%; background: {BG}; '
       f'color: {INK}; font-size: 26px; font-weight: 700; line-height: 60px; padding-left: 4px; box-sizing: border-box; text-align: center')
ARROW = (f'position: absolute; left: 50%; top: 54px; width: 32px; height: 32px; margin-left: -16px; border-radius: 50%; '
         f'background: {GRN}; border: 3px solid {BG}; box-sizing: border-box; color: #ffffff; font-size: 17px; font-weight: 700; '
         f'line-height: 25px; text-align: center')


def card(n, title, feat, desc, draw, bg, alt, href=None):
    inner = (f'{svg(draw(), bg, alt)}'
             f'<span style="{NUM}">{n}</span>'
             f'<div style="padding: 10px 11px 0; font-size: 16px; font-weight: 700; line-height: 1.35; color: {INK}">{title}</div>'
             f'<div style="padding: 3px 11px 0; font-family: Smiley,sans-serif; font-weight: 400; font-size: 21px; line-height: 1.25; color: {PUR}">{feat}</div>'
             f'<div style="padding: 3px 11px 14px; font-size: 13px; line-height: 1.5; color: {MUTED}">{desc}</div>')
    box = f'position: relative; display: block; background: #ffffff; border-radius: 13px; overflow: hidden; text-decoration: none'
    if href:
        return f'<a href="{href}" style="{box}">{inner}</a>'
    return f'<div style="{box}">{inner}</div>'


LOOP_CARD = (f'<div style="position: relative; background: {PUR}; color: #ffffff; border-radius: 13px; overflow: hidden; display: flex; '
             f'flex-direction: column; justify-content: space-between; padding: 13px; box-sizing: border-box">'
             f'<svg width="64" height="64" viewBox="0 0 64 64" aria-hidden="true" style="fill: none; stroke: #ffffff; stroke-width: 5; '
             f'stroke-linecap: round; stroke-linejoin: round"><path d="M12 20a24 24 0 1 1-3 20"></path><path d="M10 6v15h15"></path></svg>'
             f'<div><div style="font-size: 16px; font-weight: 700; line-height: 1.35">回到第 1 步</div>'
             f'<div style="padding-top: 3px; font-family: Smiley,sans-serif; font-weight: 400; font-size: 21px; line-height: 1.25; color: {LAV2}">材料追踪</div>'
             f'<div style="padding-top: 3px; font-size: 13px; line-height: 1.5; color: #ffffff">点开一管材料，看它做过哪些实验</div></div></div>')


def head(title):
    return f'''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
@font-face{{font-family:Smiley;src:url(/_blob/0815ff7c19f9d1467e482047d8e15b4e) format('woff2')}}
body{{margin:0}}
a{{color:{PURD}}}a:hover{{color:{PUR2}}}
</style>
</helmet>
'''


def tail(w, h):
    return f'''
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''


LOGO = (f'<svg width="30" height="30" viewBox="0 0 32 32" aria-hidden="true" style="flex: none">'
        f'<circle cx="16" cy="16" r="15" fill="{PUR}"></circle>'
        f'<path d="M8 19c3-7 10-10 16-8-3 1-4 3-4 5 0 4-4 7-9 6" fill="none" stroke="#ffffff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"></path>'
        f'<circle cx="19.5" cy="13.5" r="1.4" fill="#ffffff"></circle></svg>')


def site_header(active=""):
    def link(t, on):
        return (f'<a href="#" style="min-height: 44px; display: flex; align-items: center; padding: 0 9px; font-size: 15px; '
                f'font-weight: {700 if on else 500}; color: {INK if on else MUTED}; text-decoration: none">{t}</a>')
    return (f'<header style="display: flex; align-items: center; gap: 2px; padding: 8px 10px 4px 12px">'
            f'<a href="Home2.dc.html" style="display: flex; align-items: center; gap: 7px; min-height: 44px; text-decoration: none; color: {INK}; '
            f'flex-grow: 1">{LOGO}<span style="font-size: 18px; font-weight: 700">Pasero 雀角</span></a>'
            f'{link("工具", active == "tools")}{link("价格", active == "price")}'
            f'<a href="https://pasero.app/download.html" style="margin-left: 4px; background: {DARK}; color: #ffffff; border-radius: 99px; '
            f'padding: 10px 16px; font-size: 14px; font-weight: 700; text-decoration: none">下载</a></header>')


# ---------------------------------------------------------------- 推荐页 v2
def home():
    tabs = "".join(
        f'<button type="button" style="min-height: 44px; border: 0; {"border-bottom: 3px solid " + PUR2 + ";" if i == 0 else ""} '
        f'background: none; padding: 6px 11px; font-family: inherit; font-size: {18 if i == 0 else 16}px; font-weight: {700 if i == 0 else 400}; '
        f'color: {PURD if i == 0 else MUTED}">{t}</button>'
        for i, t in enumerate(["推荐", "质粒", "细胞", "作图", "组会"]))
    cover = open("/home/claude/canvas/cover_ring.html").read()
    rows = ""
    for k in range(0, 6, 2):
        a, b = CARDS[k], CARDS[k + 1]
        rows += (f'<div style="position: relative; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px">'
                 f'{card(*a, href="Detail.dc.html" if a[0] == 1 else None)}{card(*b)}<span aria-hidden="true" style="{ARROW}">→</span></div>')
    rows += (f'<div style="position: relative; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px">'
             f'{card(*CARDS[6])}{LOOP_CARD}<span aria-hidden="true" style="{ARROW}">→</span></div>')
    bench = (f'<div style="display: flex; align-items: center; gap: 14px; background: #ffffff; border-radius: 13px; padding: 10px 16px 10px 10px">'
             f'<div style="flex: none; width: 112px; border-radius: 10px; overflow: hidden">{svg(c_bench(), MINT, "手机立在台上，对着麦克风说话")}</div>'
             f'<div><div style="font-size: 16px; font-weight: 700; line-height: 1.35">动嘴不动手</div>'
             f'<div style="font-family: Smiley,sans-serif; font-weight: 400; font-size: 21px; line-height: 1.25; color: {PUR}">实验台模式</div>'
             f'<div style="font-size: 13px; line-height: 1.5; color: {MUTED}">每一步都能说一句，记进笔记</div></div></div>')
    H = 1560
    body = (f'<div style="width: 390px; height: {H}px; box-sizing: border-box; background: {BG}; color: {INK}; font-family: {FONT}; '
            f'display: flex; flex-direction: column; overflow: hidden">'
            f'{site_header()}'
            f'<div style="display: flex; gap: 4px; padding: 0 10px; align-items: center">{tabs}</div>'
            f'<div style="display: flex; align-items: center; margin: 8px 10px 10px; padding: 4px 4px 4px 16px; min-height: 46px; box-sizing: border-box; '
            f'background: #ffffff; border: 2px solid {PUR2}; border-radius: 15px"><span style="flex-grow: 1; font-size: 15px">那管 pGL3 放哪了</span>'
            f'<span style="background: {PUR}; color: #ffffff; border-radius: 11px; padding: 7px 18px; font-size: 15px; font-weight: 700">搜</span></div>'
            f'<div style="display: flex; flex-direction: column; gap: 8px; padding: 0 8px 12px; flex-grow: 1">{cover}{rows}{bench}</div>'
            f'</div>')
    return head("手机版 推荐页 v2") + body + tail(390, H)


if __name__ == "__main__":
    import sys
    open("/home/claude/canvas/project/Home2.dc.html", "w").write(home())
    from detail import detail
    open("/home/claude/canvas/project/Detail.dc.html", "w").write(detail())
