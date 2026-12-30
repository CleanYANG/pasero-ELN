"""Drawn pictures for the Digest and PCR page (computer only). Each shows what the app does, in the Pasero palette.
Facts checked against the app: built-in kits and master mix × (samples + 1) in pcr_plan.py, the 96-well layout with NTC
(pcr_plan.plate_wells), cut sites and the virtual gel (restriction_catalog / digest_diagram), recipes shared with the phone."""
import math
from story_art import tx, svg, _ic, INK, PUR, PURD, LAV, LAV2, MINT, GRN, GRNL, PAPER, MUTED

ORG, BLU, LINE = "#e0862f", "#3d7ebf", "#dfe7e1"


def _pt(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.sin(a), cy - r * math.cos(a)


def _arc(cx, cy, r, a0, a1):
    x0, y0 = _pt(cx, cy, r, a0)
    x1, y1 = _pt(cx, cy, r, a1)
    return f"M{x0:.1f} {y0:.1f}A{r} {r} 0 {1 if a1 - a0 > 180 else 0} 1 {x1:.1f} {y1:.1f}"


def _arrow(cx, cy, r, a0, a1, col=INK):
    """A curved primer arrow from a0 to a1 (degrees, clockwise from 12 o'clock); a1 < a0 runs anticlockwise."""
    lo, hi = min(a0, a1), max(a0, a1)
    d = _arc(cx, cy, r, lo, hi)
    tipx, tipy = _pt(cx, cy, r, a1)
    back = a1 - 7 if a1 > a0 else a1 + 7
    bx, by = _pt(cx, cy, r + 9, back)
    return (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M{bx:.1f} {by:.1f}L{tipx:.1f} {tipy:.1f}" stroke="{col}" stroke-width="4" stroke-linecap="round"/>')


def plasmid():
    cx, cy, r = 300, 290, 190
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#a9b4ad" stroke-width="5"/>'
    b += f'<path d="{_arc(cx, cy, r, 2, 96)}" fill="none" stroke="{PUR}" stroke-opacity=".55" stroke-width="26"/>'
    b += f'<path d="{_arc(cx, cy, r, 200, 262)}" fill="none" stroke="{GRN}" stroke-opacity=".35" stroke-width="14"/>'
    b += _arrow(cx, cy, r + 30, 0, 28) + _arrow(cx, cy, r + 30, 98, 70)
    b += tx(400, 62, "CMV-F", 21, INK, 600) + tx(538, 330, "BGH-R", 21, INK, 600)
    b += tx(74, 420, "AmpR", 15, MUTED, 500, "end")
    b += tx(cx, cy - 4, "5,428 bp", 34, INK, 700, "middle")
    b += tx(cx, cy + 32, "", 22, PUR, 500, "middle", tri=("product 810 bp", "产物 810 bp", "産物 810 bp"))
    return svg(640, 520, b, "A plasmid with two primers and the PCR product between them")


def _pick(y, kind, label, name, extra):
    b = f'<rect x="10" y="{y}" width="400" height="64" rx="16" fill="#fff" stroke="{LINE}" stroke-width="2"/>'
    b += _ic(kind, 20, y + 8)
    b += tx(80, y + 27, "", 12.5, MUTED, 500, tri=label) + tx(80, y + 49, name, 17, INK, 700)
    b += tx(366, y + 38, extra, 13, MUTED, 500, "end")
    b += f'<path d="M380 {y + 28}l7 8l7 -8" fill="none" stroke="{MUTED}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
    return b


def pick():
    b = _pick(6, "plasmid", ("Template", "模板", "テンプレート"), "pCAG-hyg", "5,428 bp")
    b += _pick(82, "primer", ("Forward primer", "正向引物", "フォワード"), "CMV-F", "Tm 60.1 °C")
    b += _pick(158, "primer", ("Reverse primer", "反向引物", "リバース"), "BGH-R", "Tm 59.4 °C")
    return svg(420, 230, b, "Template and primers picked from the library")


def mix():
    b = f'<rect x="10" y="4" width="264" height="34" rx="17" fill="{LAV}"/>' + tx(26, 27, "Toyobo · KOD One Master Mix", 14, PURD, 600)
    b += tx(296, 27, "", 13, MUTED, 500, tri=("4 samples", "4 个样本", "4 サンプル"))
    b += tx(318, 66, "", 12.5, MUTED, 600, "end", tri=("1 tube", "1 管", "1 本")) + tx(404, 66, "× 5", 12.5, PURD, 700, "end")
    rows = [("KOD One Master Mix", "10", "50"), ("CMV-F", "0.6", "3"), ("BGH-R", "0.6", "3"), ("Milli-Q", "6.8", "34")]
    for k, (n, one, all_) in enumerate(rows):
        y = 78 + k * 36
        b += f'<path d="M10 {y}H410" stroke="{LINE}" stroke-width="1.5"/>'
        b += tx(14, y + 24, n, 15, INK, 500) + tx(318, y + 24, one, 15, MUTED, 500, "end") + tx(404, y + 24, all_, 16, INK, 700, "end")
    b += f'<path d="M10 222H410" stroke="{INK}" stroke-width="2"/>'
    b += tx(14, 246, "", 13, MUTED, 500, tri=("µL · one extra tube mixed in", "µL · 多配一管", "µL · 1 本分多めに"))
    return svg(420, 256, b, "Master mix worked out for four samples plus one")


def plate():
    cols, rows, c, x0, y0 = 12, 8, 38, 44, 34
    groups = [(PUR, "GAPDH"), (GRN, "Actb"), (ORG, "Sox9"), (BLU, "Amh")]
    b = f'<rect x="8" y="8" width="{x0 + cols * c + 4}" height="{y0 + rows * c + 2}" rx="18" fill="{PAPER}" stroke="{INK}" stroke-width="2.5"/>'
    for i in range(cols):
        b += tx(x0 + i * c + c / 2, 28, str(i + 1), 11, MUTED, 600, "middle")
    for r in range(rows):
        b += tx(27, y0 + r * c + c / 2 + 4, "ABCDEFGH"[r], 11, MUTED, 600, "middle")
        for i in range(cols):
            x, y = x0 + i * c + c / 2, y0 + r * c + c / 2
            g = i // 3
            if r < 4:      # four samples, each gene in triplicate
                b += f'<circle cx="{x}" cy="{y}" r="14" fill="{groups[g][0]}" fill-opacity="{1 - r * .17:.2f}"/>'
            elif r == 4:   # NTC row
                b += f'<circle cx="{x}" cy="{y}" r="13" fill="#fff" stroke="{groups[g][0]}" stroke-width="2.5" stroke-dasharray="4 3.5"/>'
            else:
                b += f'<circle cx="{x}" cy="{y}" r="13" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>'
    lx = 44
    for col, name in groups:
        b += f'<circle cx="{lx + 7}" cy="370" r="7" fill="{col}"/>' + tx(lx + 20, 375, name, 13.5, INK, 500)
        lx += 34 + len(name) * 8.6
    b += f'<circle cx="{lx + 7}" cy="370" r="6.5" fill="#fff" stroke="{MUTED}" stroke-width="2" stroke-dasharray="3.5 3"/>' + tx(lx + 20, 375, "NTC", 13.5, INK, 500)
    return svg(516, 388, b, "A 96-well qPCR plate: four genes in triplicate for four samples, with NTC wells")


def digest():
    cx, cy, r = 110, 128, 78
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#a9b4ad" stroke-width="4.5"/>'
    b += f'<path d="{_arc(cx, cy, r, 20, 78)}" fill="none" stroke="{GRN}" stroke-opacity=".5" stroke-width="13"/>'
    for ang, name, dy in ((20, "EcoRI", -6), (78, "BamHI", 6)):
        x0_, y0_ = _pt(cx, cy, r - 13, ang)
        x1, y1 = _pt(cx, cy, r + 15, ang)
        lx, ly = _pt(cx, cy, r + 22, ang)
        b += f'<path d="M{x0_:.1f} {y0_:.1f}L{x1:.1f} {y1:.1f}" stroke="{PUR}" stroke-width="3.5" stroke-linecap="round"/>'
        b += tx(lx + 2, ly + dy, name, 14, PURD, 600)
    b += tx(cx, cy + 5, "5.4 kb", 17, INK, 700, "middle")
    # virtual gel: ladder, uncut, cut
    gx = 262
    b += f'<rect x="{gx}" y="14" width="150" height="230" rx="14" fill="#13241d"/>'
    for y, w in ((44, 2.5), (62, 2.5), (84, 4), (108, 2.5), (136, 2.5), (166, 4), (196, 2.5), (220, 2.5)):
        b += f'<path d="M{gx + 16} {y}h28" stroke="#9fb3a8" stroke-width="{w}" stroke-linecap="round"/>'
    b += f'<path d="M{gx + 61} 70h28" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'
    b += f'<path d="M{gx + 106} 78h28" stroke="{GRNL}" stroke-width="5" stroke-linecap="round"/><path d="M{gx + 106} 186h28" stroke="{GRNL}" stroke-width="4" stroke-linecap="round"/>'
    b += tx(gx + 162, 83, "4.6 kb", 13, MUTED, 500) + tx(gx + 162, 191, "0.8 kb", 13, MUTED, 500)
    b += tx(gx + 75, 262, "", 12, MUTED, 500, "middle", tri=("uncut", "未切", "未切断")) + tx(gx + 120, 262, "", 12, MUTED, 500, "middle", tri=("cut", "切后", "切断"))
    return svg(480, 270, b, "Cut sites on a plasmid and the virtual gel for the digest")


def sync():
    def mini(cx, cy, r):
        return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#a9b4ad" stroke-width="3"/>'
                f'<path d="{_arc(cx, cy, r, 2, 96)}" fill="none" stroke="{PUR}" stroke-opacity=".6" stroke-width="{r * .2:.1f}"/>')
    b = f'<rect x="20" y="12" width="300" height="190" rx="14" fill="#fff" stroke="{INK}" stroke-width="3"/><path d="M0 214H340" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    b += mini(104, 106, 54)
    for k, w in enumerate((92, 70, 84, 60)):
        b += f'<rect x="196" y="{62 + k * 26}" width="{w}" height="10" rx="5" fill="{LAV2 if k == 0 else LINE}"/>'
    b += f'<rect x="470" y="0" width="124" height="218" rx="22" fill="#fff" stroke="{INK}" stroke-width="3"/><rect x="512" y="10" width="40" height="7" rx="3.5" fill="{INK}"/>'
    b += mini(532, 86, 38)
    for k, w in enumerate((84, 60, 74)):
        b += f'<rect x="490" y="{146 + k * 20}" width="{w}" height="9" rx="4.5" fill="{LAV2 if k == 0 else LINE}"/>'
    b += (f'<path d="M362 96H448" stroke="{GRN}" stroke-width="3.5" stroke-linecap="round"/><path d="M438 86l10 10l-10 10" fill="none" stroke="{GRN}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'
          f'<path d="M448 128H362" stroke="{PUR}" stroke-width="3.5" stroke-linecap="round"/><path d="M372 118l-10 10l10 10" fill="none" stroke="{PUR}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>')
    return svg(600, 222, b, "The same reaction on the computer and on the phone")


BIG = ("Pick it all from your library.", "样本、引物、试剂，都从库里选。", "サンプルもプライマーも試薬も、ライブラリから。")
CARDS = [  # class, drawing, title, lines
    ("hero", plasmid, ("See the product first", "产物多大，先看到", "産物を先に確認"),
     [("Where each primer binds and how long the product is, drawn as soon as you pick them", "引物结合在哪、产物多长，选完就画出来", "プライマーの位置と産物の長さを、選んだらすぐ図に")]),
    ("pick", pick, ("Pick from the library", "从库里选", "ライブラリから選ぶ"),
     [("Templates and primers you already saved, no retyping", "模板和引物直接选库里存好的，不用再打一遍", "保存済みのテンプレートとプライマーを選ぶだけ")]),
    ("mix", mix, ("Master mix, worked out", "Master mix 算好了", "マスターミックスを計算"),
     [("Common kits are built in", "内置常用试剂盒的配方", "よく使うキットのレシピを内蔵", "ps-hl"),
      ("Toyobo, Takara, NEB and Thermo, for PCR and qPCR. Save your own recipe too", "Toyobo、Takara、NEB、Thermo，PCR 和 qPCR 都有。也能存自己的配方", "Toyobo・タカラ・NEB・Thermo、PCR も qPCR も。自分のレシピも保存")]),
    ("plate", plate, ("qPCR on a 96-well plate", "qPCR 的 96 孔板", "qPCR の 96 ウェル"),
     [("Samples and genes laid out in the wells for you, NTC included", "样本和基因自动排进孔里，带 NTC", "サンプルと遺伝子を自動で配置、NTC も")]),
    ("digest", digest, ("Digest", "酶切", "制限酵素"),
     [("Pick enzymes and plasmids: cut sites and the virtual gel first, master mix with it", "选酶、选质粒，切点和虚拟胶先看到，Master mix 一起算", "酵素とプラスミドを選ぶと、切断部位と仮想ゲル、マスターミックスまで")]),
    ("sync", sync, ("Computer and phone, in sync", "电脑和手机同步", "PC とスマホで同期"),
     [("Set it up at your desk, follow it on your phone at the bench", "在电脑上配好，拿手机去实验台照着加", "デスクで設定、ベンチではスマホを見ながら")]),
]


def story(t):
    """The computer-only picture story. t is site_gen.t."""
    out = '<div class="ps">' + t(*BIG, tag="p", cls="ps-big") + '<div class="ps-grid">'
    for cls, draw, title, lines in CARDS:
        cap = t(*title, tag="b") + "".join(t(*ln[:3], cls=ln[3] if len(ln) > 3 else "") for ln in lines)
        out += f'<figure class="ps-card ps-{cls}"><figcaption>{cap}</figcaption><div class="ps-art">{draw()}</div></figure>'
    return out + '</div></div>'
