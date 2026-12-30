"""Drawn pictures for the Cells page. Checked against the app: vessels and the 13 built-in transfection reagents in
vessel_catalog.py (Lipofectamine 3000 on a 24-well plate: 0.5 µg DNA, 1.5 µL reagent, 25 µL Opti-MEM, P3000 2 µL per µg —
the vendor's own figures), groups coloured in violet shades down the columns (cell_vessel_ui.group_wells), plasmid mass
per well ÷ concentration = volume (transfection_plasmids.py), the culture timeline with a branch to a new cell
(cell_timeline.py), the split worked out from growth areas (vessel_catalog.split_plan), Cellosaurus search
(cell_public_search.py), and the same on the phone (src/cellCulture)."""
from story_art import tx, svg, _ic, INK, PUR, PURD, LAV, LAV2, MINT, GRN, GRNL, PAPER, MUTED

ORG, BLU, LINE = "#e0862f", "#3b7dc4", "#dfe7e1"
G = [("#7658b0", ("Control", "对照", "コントロール")), ("#c3b0e6", ("GFP", "GFP", "GFP")), ("#4c3c78", ("shSox9", "shSox9", "shSox9"))]


def plate24():
    x0, y0, s, r = 96, 108, 92, 37
    b = f'<path d="M34 20H598a16 16 0 0 1 16 16V438a16 16 0 0 1 -16 16H64L18 408V36a16 16 0 0 1 16 -16z" fill="{PAPER}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    for i in range(6):
        b += tx(x0 + i * s, 52, str(i + 1), 14, MUTED, 600, "middle")
    for rr in range(4):
        b += tx(40, y0 + rr * s + 5, "ABCD"[rr], 14, MUTED, 600, "middle")
        for i in range(6):
            x, y = x0 + i * s, y0 + rr * s
            if i < 3:
                col = G[i][0]
                b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" fill-opacity=".9" stroke="{INK}" stroke-width="2"/>'
                b += f'<path d="M{x - 22} {y - 14}a28 28 0 0 1 20 -14" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="4" stroke-linecap="round"/>'
            else:
                b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#c9d3cc" stroke-width="2"/>'
    lx = 30
    for col, name in G:
        b += f'<circle cx="{lx + 10}" cy="490" r="10" fill="{col}"/>' + tx(lx + 28, 496, "", 16, INK, 600, tri=name)
        b += tx(lx + 28 + 76, 496, "", 14, MUTED, 500, tri=("4 wells", "4 孔", "4 ウェル"))
        lx += 196
    return svg(640, 514, b, "A 24-well plate with three transfection groups, each in its own shade")


def plasmids():
    rows = [("pCAG-GFP", "620 ng/µL", "0.81 µL"), ("pLKO-shSox9", "480 ng/µL", "1.04 µL")]
    b = tx(300, 18, "", 12.5, MUTED, 600, "end", tri=("per well", "每孔", "1 ウェル")) + tx(404, 18, "", 12.5, PURD, 700, "end", tri=("add", "加", "加える量"))
    for k, (name, conc, vol) in enumerate(rows):
        y = 28 + k * 76
        b += f'<rect x="6" y="{y}" width="408" height="64" rx="16" fill="#fff" stroke="{LINE}" stroke-width="2"/>' + _ic("plasmid", 16, y + 8)
        b += tx(76, y + 28, name, 16.5, INK, 700) + tx(76, y + 48, conc, 12.5, MUTED, 500)
        b += tx(300, y + 39, "500 ng", 14.5, MUTED, 500, "end") + tx(402, y + 40, vol, 17, INK, 700, "end")
    return svg(420, 178, b, "Plasmids picked from the library: mass per well turned into a volume")


def reagent():
    b = f'<rect x="10" y="4" width="190" height="34" rx="17" fill="{LAV}"/>' + tx(26, 27, "Lipofectamine 3000", 14, PURD, 600)
    b += tx(404, 27, "", 13, MUTED, 500, "end", tri=("24-well · 12 wells", "24 孔板 · 12 孔", "24 ウェル · 12 ウェル"))
    b += tx(318, 66, "", 12.5, MUTED, 600, "end", tri=("1 well", "1 孔", "1 ウェル")) + tx(404, 66, "× 12", 12.5, PURD, 700, "end")
    rows = [("Opti-MEM", "25 µL", "300"), ("Lipofectamine 3000", "1.5 µL", "18"), ("DNA", "0.5 µg", "6 µg"), ("P3000", "1 µL", "12")]
    for k, (n, one, all_) in enumerate(rows):
        y = 78 + k * 36
        b += f'<path d="M10 {y}H410" stroke="{LINE}" stroke-width="1.5"/>'
        b += tx(14, y + 24, n, 15, INK, 500) + tx(318, y + 24, one, 15, MUTED, 500, "end") + tx(404, y + 24, all_, 16, INK, 700, "end")
    b += f'<path d="M10 222H410" stroke="{INK}" stroke-width="2"/>'
    b += tx(14, 246, "", 13, MUTED, 500, tri=("The vendor's own figures for this plate", "这块板用的是厂家给的用量", "このプレートはメーカーの推奨量"))
    return svg(420, 256, b, "Lipofectamine 3000 amounts for twelve wells of a 24-well plate")


def timeline():
    y = 96
    nodes = [(90, GRN, ("Thaw", "复苏", "融解"), "12-10", "P3"), (270, INK, ("Passage", "传代", "継代"), "12-13", "P4"),
             (450, INK, ("Passage", "传代", "継代"), "12-17", "P5"), (630, PUR, ("Transfection", "转染", "導入"), "12-18", ""),
             (810, BLU, ("Freeze", "冻存", "凍結"), "12-24", "P6")]
    b = _ic("cell", 20, 10) + tx(82, 32, "293T / HEK293T", 18, INK, 700) + tx(82, 52, "", 12.5, MUTED, 500, tri=("5 operations", "5 次操作", "操作 5 回"))
    b += f'<path d="M90 {y}H810" stroke="#c9d2cd" stroke-width="4" stroke-linecap="round"/>'
    for x, col, lab, day, p in nodes:
        b += f'<circle cx="{x}" cy="{y}" r="13" fill="{col}" stroke="#fff" stroke-width="4"/>'
        b += tx(x, y + 40, "", 15.5, INK, 600, "middle", tri=lab) + tx(x, y + 60, day + (" · " + p if p else ""), 12.5, MUTED, 500, "middle")
    # the split worked out under the second passage
    px = 450
    b += f'<path d="M{px} {y + 70}V{y + 88}" stroke="{LINE}" stroke-width="2"/>'
    b += f'<rect x="{px - 128}" y="{y + 88}" width="256" height="78" rx="16" fill="{PAPER}" stroke="{LINE}" stroke-width="2"/>'
    b += f'<circle cx="{px - 86}" cy="{y + 127}" r="27" fill="#fff" stroke="{INK}" stroke-width="2.5"/><circle cx="{px - 86}" cy="{y + 127}" r="21" fill="{MINT}"/>'
    b += f'<path d="M{px - 50} {y + 127}h30" stroke="{GRN}" stroke-width="3" stroke-linecap="round"/><path d="M{px - 28} {y + 119}l8 8l-8 8" fill="none" stroke="{GRN}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
    b += f'<rect x="{px - 8}" y="{y + 100}" width="80" height="54" rx="8" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
    for i in range(6):
        b += f'<circle cx="{px + 6 + (i % 3) * 26}" cy="{y + 114 + (i // 3) * 26}" r="9.5" fill="{MINT}" stroke="{GRN}" stroke-width="1.5"/>'
    b += tx(px + 100, y + 124, "1:6", 17, INK, 700, "middle") + tx(px + 100, y + 142, "2 mL", 12, MUTED, 500, "middle")
    # the branch to a new cell
    bx = 810
    b += f'<path d="M{bx} {y - 13}C{bx} {y - 56} {bx + 30} {y - 62} {bx + 64} {y - 62}" fill="none" stroke="{BLU}" stroke-width="3" stroke-dasharray="6 5" stroke-linecap="round"/>'
    b += f'<rect x="{bx + 66}" y="{y - 88}" width="150" height="52" rx="14" fill="#e4eef8" stroke="{BLU}" stroke-width="2"/>'
    b += tx(bx + 141, y - 68, "", 11.5, "#285a94", 600, "middle", tri=("new cell", "新细胞", "新しい細胞")) + tx(bx + 141, y - 49, "293T-GFP", 15.5, INK, 700, "middle")
    return svg(1040, 268, b, "One cell's history: thaw, passages, a transfection, a freeze, and a branch to a new cell")


def search():
    b = f'<rect x="6" y="6" width="408" height="46" rx="23" fill="#fff" stroke="{PUR}" stroke-width="2"/>'
    b += f'<circle cx="34" cy="28" r="8" fill="none" stroke="{PUR}" stroke-width="2.5"/><path d="M40 34l6 6" stroke="{PUR}" stroke-width="2.5" stroke-linecap="round"/>' + tx(58, 35, "HeLa", 18, INK, 600)
    b += tx(398, 34, "Cellosaurus", 12.5, MUTED, 500, "end")
    rows = [("HeLa", "CVCL_0030 · Homo sapiens", True), ("HeLa S3", "CVCL_0058 · Homo sapiens", False)]
    for k, (name, meta, on) in enumerate(rows):
        y = 68 + k * 76
        b += f'<rect x="6" y="{y}" width="408" height="64" rx="16" fill="#fff" stroke="{LINE}" stroke-width="2"/>' + _ic("cell", 16, y + 8)
        b += tx(76, y + 28, name, 16.5, INK, 700) + tx(76, y + 48, meta, 12.5, MUTED, 500)
        if on:
            b += f'<rect x="286" y="{y + 15}" width="116" height="34" rx="17" fill="{GRN}"/>' + tx(344, y + 37, "", 13, "#fff", 600, "middle", tri=("+ My Cells", "+ 我的细胞", "+ マイセル"))
        else:
            b += f'<rect x="286" y="{y + 15}" width="116" height="34" rx="17" fill="#fff" stroke="{LINE}" stroke-width="2"/>' + tx(344, y + 37, "", 13, MUTED, 500, "middle", tri=("+ My Cells", "+ 我的细胞", "+ マイセル"))
    return svg(420, 214, b, "Searching the public Cellosaurus database and adding a cell line to My Cells")


def sync():
    def mini(x, y, s):
        out = f'<rect x="{x}" y="{y}" width="{s * 6.6:.0f}" height="{s * 4.6:.0f}" rx="{s * .5:.0f}" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'
        for rr in range(4):
            for i in range(6):
                col = G[i][0] if i < 3 else "#fff"
                out += f'<circle cx="{x + s * (.8 + i):.1f}" cy="{y + s * (.8 + rr):.1f}" r="{s * .36:.1f}" fill="{col}"' + ("" if i < 3 else f' stroke="#c9d3cc" stroke-width="1.2"') + '/>'
        return out
    b = f'<rect x="20" y="12" width="300" height="190" rx="14" fill="#fff" stroke="{INK}" stroke-width="3"/><path d="M0 214H340" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    b += mini(38, 50, 24)
    for k, w in enumerate((92, 70, 84, 60)):
        b += f'<rect x="212" y="{62 + k * 26}" width="{w}" height="10" rx="5" fill="{LAV2 if k == 0 else LINE}"/>'
    b += f'<rect x="470" y="0" width="124" height="218" rx="22" fill="#fff" stroke="{INK}" stroke-width="3"/><rect x="512" y="10" width="40" height="7" rx="3.5" fill="{INK}"/>'
    b += mini(484, 44, 14.5)
    for k, w in enumerate((84, 60, 74)):
        b += f'<rect x="490" y="{136 + k * 22}" width="{w}" height="9" rx="4.5" fill="{LAV2 if k == 0 else LINE}"/>'
    b += (f'<path d="M362 96H448" stroke="{GRN}" stroke-width="3.5" stroke-linecap="round"/><path d="M438 86l10 10l-10 10" fill="none" stroke="{GRN}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'
          f'<path d="M448 128H362" stroke="{PUR}" stroke-width="3.5" stroke-linecap="round"/><path d="M372 118l-10 10l10 10" fill="none" stroke="{PUR}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>')
    return svg(600, 222, b, "The same transfection on the computer and on the phone")


BIG = ("Transfection, without writing it all out again.", "转染，不用再手写一遍。", "トランスフェクション、もう書き直さない。")
CARDS = [
    ("ps-hero", plate24, ("See the plate before you pipette", "加样之前，先看到这块板", "ピペットの前に、プレートを確認"),
     [("Dishes, plates and flasks drawn to size; each group gets its own wells and its own shade", "皿、板、瓶按真实大小画，每组占哪几个孔、什么颜色，一眼看清", "ディッシュ・プレート・フラスコを実寸で。グループごとにウェルと色を表示")]),
    ("ps-pick", plasmids, ("Plasmids from your library", "质粒从库里选", "プラスミドはライブラリから"),
     [("The concentration is already there, so ng per well becomes µL for you", "浓度库里有，每孔多少 ng 直接算成多少 µL", "濃度は登録済み。1 ウェルの ng をそのまま µL に")]),
    ("ps-mix", reagent, ("Reagent amounts, worked out", "转染试剂算好了", "試薬の量を計算"),
     [("13 transfection reagents built in", "内置 13 种转染试剂", "13 種類の導入試薬を内蔵", "ps-hl"),
      ("Lipofectamine, PEI, FuGENE, jetPRIME and more. Add your own, and see what you used last time", "Lipofectamine、PEI、FuGENE、jetPRIME 等。也能加自己的，还会提示上次的用量", "Lipofectamine・PEI・FuGENE・jetPRIME など。自分の試薬も追加、前回の量も表示")]),
    ("ps-wide ps-line", timeline, ("Everything this cell has been through", "这株细胞走过的路", "この細胞のこれまで"),
     [("Thaw, every passage, freeze and the notes in between on one line. Splits are worked out from the two vessels", "复苏、每次传代、冻存和中间的笔记都在一条线上。传代按两个容器的面积算好分多少", "融解・継代・凍結とその間のノートを 1 本の線に。継代は 2 つの容器の面積から計算")]),
    ("ps-digest", search, ("Search public cell lines", "搜公共细胞", "公開細胞株を検索"),
     [("Find a line in Cellosaurus and add it to My Cells in one tap", "在 Cellosaurus 里搜到，点一下加到「我的细胞」", "Cellosaurus で検索して、ワンタップでマイセルに追加")]),
    ("ps-plate ps-both", sync, ("Computer and phone, in sync", "电脑和手机同步", "PC とスマホで同期"),
     [("Plan it at your desk, follow the plate on your phone in the hood", "在电脑上配好，进细胞间拿手机照着这块板加", "デスクで設定、クリーンベンチではスマホでプレートを確認")]),
]


def story(t, base=""):
    out = '<div class="ps ps-cell">' + t(*BIG, tag="p", cls="ps-big") + '<div class="ps-grid">'
    for cls, draw, title, lines in CARDS:
        cap = t(*title, tag="b") + "".join(t(*ln[:3], cls=ln[3] if len(ln) > 3 else "") for ln in lines)
        swipe = (f'<span class="ps-swipe" aria-hidden="true">' + t("Swipe", "向右滑", "右へスワイプ") + '<svg width="18" height="12" viewBox="0 0 18 12"><path d="M1 6h14M11 1.5L15.5 6L11 10.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></span>') if "ps-line" in cls else ""
        out += f'<figure class="ps-card {cls}"><figcaption>{cap}</figcaption>{swipe}<div class="ps-art">{draw()}</div></figure>'
    return out + '</div></div>'
