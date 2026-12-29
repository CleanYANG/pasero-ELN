"""工具页草图（手机版，卡片模式）→ project/Tools.dc.html"""
from gen import INK, MUTED, PUR, PURD, LAV, LAV2, GRN, MINT, GRNL, DARK, S, svg, head, tail, site_header

N = f'fill="none" {S}'
WHITE, CARD = "#ffffff", "#f6f8f5"


def i_map():
    return (f'<circle cx="90" cy="62" r="34" fill="none" stroke="#d9d2e6" stroke-width="9"></circle>'
            f'<path d="M90 28a34 34 0 0 1 33 26" fill="none" stroke="{PUR}" stroke-width="9"></path>'
            f'<path d="M110 90a34 34 0 0 1-38 3" fill="none" stroke="{GRN}" stroke-width="9"></path>'
            f'<text x="90" y="67" text-anchor="middle" font-size="13" font-weight="700" fill="{INK}">pGL3</text>')


def i_protocol():
    return (f'<rect x="58" y="22" width="52" height="66" rx="5" fill="#fff" {S}></rect>'
            + "".join(f'<path d="M67 {38 + 10 * k}H{101 - 12 * (k % 2)}" {N}></path>' for k in range(4))
            + f'<circle cx="114" cy="80" r="14" fill="#fff" {S}></circle><path d="M124 90l10 10" {N}></path>')


def i_qpcr():
    pts = " ".join(f"{30 + x * 6},{98 - 70 / (1 + 2.718 ** (-(x - 10) / 2))}" for x in range(21))
    pts2 = " ".join(f"{30 + x * 6},{98 - 60 / (1 + 2.718 ** (-(x - 13) / 2))}" for x in range(21))
    return (f'<path d="M28 20V98H154" {N}></path>'
            f'<polyline points="{pts}" fill="none" stroke="{PUR}" stroke-width="3"></polyline>'
            f'<polyline points="{pts2}" fill="none" stroke="{GRN}" stroke-width="3"></polyline>'
            f'<path d="M28 70H154" stroke="{MUTED}" stroke-width="1.5" stroke-dasharray="4 4"></path>')


def i_plot():
    return (f'<path d="M34 20V98H150" {N}></path>'
            f'<rect x="52" y="56" width="22" height="42" rx="3" fill="{LAV2}"></rect>'
            f'<rect x="88" y="34" width="22" height="64" rx="3" fill="{PUR}"></rect>'
            f'<rect x="124" y="62" width="22" height="36" rx="3" fill="{GRNL}"></rect>'
            f'<text x="99" y="28" text-anchor="middle" font-size="18" font-weight="700" fill="{INK}">**</text>')


def i_ligation():
    return (f'<rect x="30" y="50" width="50" height="14" rx="7" fill="{PUR}"></rect>'
            f'<path d="M96 57h40" fill="none" stroke="{GRN}" stroke-width="14" stroke-linecap="round"></path>'
            f'<text x="88" y="92" text-anchor="middle" font-size="15" font-weight="700" fill="{INK}">1 : 3</text>')


def i_conc():
    return (f'<text x="90" y="50" text-anchor="middle" font-size="16" font-weight="700" fill="{INK}">ng/µL</text>'
            f'<path d="M70 62l20 10 20-10" {N}></path>'
            f'<text x="90" y="96" text-anchor="middle" font-size="16" font-weight="700" fill="{PUR}">nM</text>')


def i_primer():
    return (f'<text x="90" y="50" text-anchor="middle" font-size="14" font-weight="700" fill="{INK}" letter-spacing="2">ATGCGC</text>'
            f'<path d="M44 62h86l-8-6" {N}></path>'
            f'<text x="90" y="94" text-anchor="middle" font-size="15" font-weight="700" fill="{GRN}">Tm 62 °C</text>')


def i_molar():
    return (f'<path d="M78 24h24M82 24v26l-20 40h56l-20-40V24" fill="#fff" {S}></path>'
            f'<path d="M66 82l10-20h28l10 20z" fill="{GRNL}"></path>')


def i_dilution():
    return "".join(f'<path d="M{40 + 38 * k} 34v46a9 9 0 0 0 18 0V34" fill="#fff" {S}></path>'
                   f'<rect x="{42 + 38 * k}" y="{58 + 0}" width="14" height="26" rx="6" fill="{PUR}" opacity="{1 - k * 0.3:.1f}"></rect>'
                   for k in range(3))


def i_mix():
    return (f'<rect x="64" y="30" width="52" height="60" rx="8" fill="#fff" {S}></rect>'
            f'<text x="90" y="68" text-anchor="middle" font-size="17" font-weight="700" fill="{PUR}">×n+1</text>')


def i_cells():
    cells = ""
    for j in range(3):
        for i in range(3):
            cells += f'<rect x="{58 + i * 22}" y="{26 + j * 22}" width="22" height="22" fill="none" stroke="{INK}" stroke-width="2"></rect>'
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="3.5" fill="{GRN}"></circle>' for x, y in ((66, 34), (84, 40), (100, 58), (72, 76), (112, 80), (94, 30)))
    return cells + dots


# 名称, 一句话, 图, 底色, 封面高, 链接, 标签
TOOLS = [
    ("质粒图和基因图", "输入基因名画出结构；也能打开 GenBank、SnapGene 文件", i_map, LAV, 140, "figure.html", "作图"),
    ("贴表出图", "贴上表格，出柱状、箱线、点图，统计检验自动选", i_plot, MINT, 120, "plot.html", "作图"),
    ("qPCR ΔΔCt", "贴 Ct 值，出 ΔCt、ΔΔCt、倍数变化和 p 值", i_qpcr, MINT, 120, "qpcr-ddct-calculator.html", "算数"),
    ("找 Protocol", "搜 Bio-protocol、STAR Protocols，下载 PDF，用 AI 整理", i_protocol, LAV, 140, "protocol-organizer.html", "文献"),
    ("引物 Tm", "Tm、GC%、3′ 端检查、反向互补", i_primer, MINT, 100, "primer-tm-calculator.html", "算数"),
    ("细胞计数和铺板", "计数板读数换成 cells/mL 和活率，再算每块板的体积", i_cells, MINT, 120, "cell-seeding-calculator.html", "细胞"),
    ("连接", "插入片段 : 载体摩尔比，换成 ng 和 µL", i_ligation, LAV, 100, "ligation-calculator.html", "算数"),
    ("稀释", "C1V1 = C2V2，梯度稀释一起排好", i_dilution, LAV, 100, "dilution-calculator.html", "算数"),
    ("DNA 浓度换算", "ng/µL、nM、copies/µL 互换", i_conc, MINT, 100, "dna-concentration-converter.html", "算数"),
    ("配溶液", "按分子量算要称多少克", i_molar, MINT, 100, "molarity-calculator.html", "算数"),
]


def card(name, desc, draw, bg, h, href, tag):
    h = h - 30
    cover = (f'<div style="height: {h}px; border-bottom: 1px solid #edf1ee; display: flex; align-items: center; justify-content: center">'
             + svg(draw(), WHITE, name, 180, 120, f"display: block; width: 100%; height: {h}px") + '</div>')
    return (f'<a href="https://pasero.app/tools/{href}" style="display: flex; flex-direction: column; background: {WHITE}; border: 1px solid #e3e9e4; border-radius: 13px; '
            f'text-decoration: none; color: {INK}; flex: none">{cover}'
            f'<div style="padding: 9px 11px 11px; display: flex; flex-direction: column; gap: 3px">'
            f'<span style="font-size: 16px; font-weight: 700; line-height: 1.3">{name}</span>'
            f'<span style="font-size: 12.5px; line-height: 1.5; color: {MUTED}">{desc}</span>'
            f'<span style="margin-top: 4px; font-size: 11.5px; color: {GRN}">免费 · 网页直接用</span></div></a>')


def build():
    tabs = "".join(
        f'<span style="padding: 6px 4px; border-bottom: 3px solid {PUR if k == 0 else "transparent"}; '
        f'font-size: {17 if k == 0 else 15}px; font-weight: {700 if k == 0 else 400}; color: {PURD if k == 0 else MUTED}">{t}</span>'
        for k, t in enumerate(["全部", "算数", "作图", "细胞", "文献"]))
    intro = (f'<div style="margin: 6px 14px 14px">'
             f'<div style="font-size: 22px; font-weight: 700; line-height: 1.3">10 个免费小工具，打开网页就能用</div>'
             f'<div style="margin-top: 6px; font-size: 13.5px; line-height: 1.6; color: {MUTED}">不用注册，不用下载。算完想存下来？Pasero 里都有，还能直接写进笔记。'
             f'<a href="https://pasero.app/download.html" style="color: {PUR}; font-weight: 700; text-decoration: none"> 下载 Pasero →</a></div></div>')
    cols = ["", ""]
    hs = [0, 0]
    for t in TOOLS:
        k = 0 if hs[0] <= hs[1] else 1
        cols[k] += card(*t)
        hs[k] += t[4] + 80
    grid = (f'<div style="display: flex; gap: 10px; padding: 0 12px 16px; align-items: flex-start">'
            + "".join(f'<div style="flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; gap: 10px">{c}</div>' for c in cols)
            + '</div>')
    body = (f'<div style="width: 390px; min-height: 1500px; box-sizing: border-box; background: #ffffff; color: {INK}; '
            f"font-family: 'DM Sans','PingFang SC','Noto Sans SC','Microsoft YaHei',sans-serif; display: flex; flex-direction: column\">"
            + site_header("tools")
            + f'<div style="display: flex; gap: 18px; padding: 4px 14px 8px">{tabs}</div>'
            + intro + grid + '</div>')
    return head("手机版 工具页（卡片）") + body + tail(390, 1500)


if __name__ == "__main__":
    open("/home/claude/canvas/project/Tools.dc.html", "w").write(build())
    print("ok")
