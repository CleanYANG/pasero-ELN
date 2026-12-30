"""Drawn pictures for the Sequencing page. Checked against the app: BigDye v3.1 recipes in pcr_plan.KITS (mode "seq"),
the read map in read_map.py (unreadable first ~40 bp, clean to ~800, rarely past 1000), file name -> well -> sample in
read_wells.py (ticked wells have a file, dashed "?" wells are waiting), alignment in sanger_align.py, and saving a
correct clone as a plasmid under its parent with the evidence line (plasmid_clones.py)."""
import math
from story_art import tx, svg, _ic, INK, PUR, PURD, LAV, LAV2, MINT, GRN, GRNL, PAPER, MUTED
from pcr_art import _pt, _arc, _arrow

ORG, BLU, RED, LINE, AMB = "#e0862f", "#3d7ebf", "#c8444a", "#dfe7e1", "#c98a16"
BASE = {"A": GRN, "C": BLU, "G": INK, "T": RED}
MONO = "font-family=\"'DM Mono','SF Mono',Menlo,Consolas,monospace\""


def _mono(x, y, s, size, fill, w=500):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="middle" {MONO}>{s}</text>'


def align():
    ref = "GCTAGCGCCACCATGGTGAGCA"
    read = "GCTAGCGCCACCACGGTGAGCA"
    x0, step = 60, 25.5
    bad = 13
    b = f'<rect x="8" y="6" width="238" height="38" rx="19" fill="{MINT}"/>' + tx(127, 31, "", 15, "#11503f", 600, "middle", tri=("99.8% identical · 1 difference", "一致率 99.8% · 1 处不同", "一致率 99.8% · 相違 1 か所"))
    b += tx(632, 31, "A3 · clone 3 · M13-F", 14, MUTED, 500, "end")
    bx = x0 + bad * step
    b += f'<rect x="{bx - 14}" y="78" width="28" height="318" rx="10" fill="#fdeedd"/>'
    b += tx(14, 112, "", 12.5, MUTED, 600, tri=("Ref", "参考", "参照")) + tx(14, 152, "", 12.5, MUTED, 600, tri=("Read", "读到", "リード"))
    for i, (r, q) in enumerate(zip(ref, read)):
        x = x0 + i * step
        b += _mono(x, 113, r, 19, INK if i != bad else ORG, 600 if i == bad else 500)
        b += _mono(x, 153, q, 19, INK if i != bad else ORG, 700 if i == bad else 500)
        if i != bad:
            b += f'<path d="M{x} 122v10" stroke="#c9d3cc" stroke-width="1.5"/>'
    b += tx(bx, 70, "418", 12.5, ORG, 700, "middle")
    base_y = 392
    b += f'<path d="M40 {base_y}H632" stroke="{LINE}" stroke-width="1.5"/>'
    hs = [150, 176, 138, 190, 160, 172, 148, 184, 166, 142, 178, 158, 188, 120, 170, 152, 182, 146, 174, 164, 186, 140]
    for i, q in enumerate(read):
        x, h = x0 + i * step, hs[i]
        w = 13
        d = f"M{x - w:.1f} {base_y}C{x - w * .45:.1f} {base_y} {x - w * .42:.1f} {base_y - h} {x:.1f} {base_y - h}C{x + w * .42:.1f} {base_y - h} {x + w * .45:.1f} {base_y} {x + w:.1f} {base_y}"
        b += f'<path d="{d}" fill="{BASE[q]}" fill-opacity=".13" stroke="{BASE[q]}" stroke-width="2.4" stroke-linejoin="round"/>'
    lx = 420
    for k, base in enumerate("ACGT"):
        b += f'<path d="M{lx + k * 54} 428h16" stroke="{BASE[base]}" stroke-width="3.5" stroke-linecap="round"/>' + _mono(lx + k * 54 + 28, 433, base, 14, MUTED, 600)
    return svg(640, 440, b, "A Sanger read aligned to the reference over its trace, one difference marked")


def reach():
    cx, cy, r = 140, 160, 100
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#a9b4ad" stroke-width="4.5"/>'
    segs = [(14, 50, .85), (50, 86, .7), (86, 122, .5), (122, 150, .3), (150, 172, .14)]
    for a0, a1, op in segs:
        b += f'<path d="{_arc(cx, cy, r, a0, a1 + .6)}" fill="none" stroke="{GRN}" stroke-opacity="{op}" stroke-width="18"/>'
    b += _arrow(cx, cy, r + 24, -14, 12)
    b += tx(cx - 40, 30, "M13-F", 15, INK, 600, "end")
    mx0, my0 = _pt(cx, cy, r - 14, 70)
    mx1, my1 = _pt(cx, cy, r + 14, 70)
    b += f'<path d="M{mx0:.1f} {my0:.1f}L{mx1:.1f} {my1:.1f}" stroke="{ORG}" stroke-width="4" stroke-linecap="round"/>'
    b += tx(mx1 + 8, my1 + 2, "", 13.5, ORG, 600, tri=("your insert", "你的插入", "インサート"))
    b += tx(cx, cy - 2, "", 14, MUTED, 500, "middle", tri=("reads clean to", "读得清到", "きれいに読める")) + tx(cx, cy + 24, "~800 bp", 22, INK, 700, "middle")
    rx, ry, rw = 276, 196, 136
    b += tx(rx, ry - 12, "", 13, MUTED, 500, tri=("bp from the primer", "离引物多少 bp", "プライマーから bp"))
    for k, op in enumerate((.85, .7, .5, .3)):
        b += f'<rect x="{rx + k * 27}" y="{ry}" width="27.5" height="14" fill="{GRN}" fill-opacity="{op}"/>'
    b += f'<rect x="{rx + 108}" y="{ry}" width="28" height="14" fill="{GRN}" fill-opacity=".14"/>'
    b += tx(rx, ry + 34, "40", 12.5, MUTED, 600) + tx(rx + 108, ry + 34, "800", 12.5, MUTED, 600, "middle")
    return svg(420, 280, b, "Where a sequencing primer binds and how far its read stays clean")


def mix():
    b = f'<rect x="10" y="4" width="238" height="34" rx="17" fill="{LAV}"/>' + tx(26, 27, "", 14, PURD, 600, tri=("BigDye v3.1 · official 20 µL", "BigDye v3.1 · 官方 20 µL", "BigDye v3.1 · 公式 20 µL"))
    b += tx(404, 27, "", 13, MUTED, 500, "end", tri=("8 samples", "8 个样本", "8 サンプル"))
    b += tx(318, 66, "", 12.5, MUTED, 600, "end", tri=("1 tube", "1 管", "1 本")) + tx(404, 66, "× 9", 12.5, PURD, 700, "end")
    rows = [("BigDye Ready Reaction Mix", "8", "72"), ("M13-F  3.2 µM", "1", "9")]
    for k, (n, one, all_) in enumerate(rows):
        y = 78 + k * 36
        b += f'<path d="M10 {y}H410" stroke="{LINE}" stroke-width="1.5"/>'
        b += tx(14, y + 24, n, 15, INK, 500) + tx(318, y + 24, one, 15, MUTED, 500, "end") + tx(404, y + 24, all_, 16, INK, 700, "end")
    b += f'<path d="M10 150H410" stroke="{INK}" stroke-width="2"/>'
    prog = [("96 °C", "10 s"), ("50 °C", "5 s"), ("60 °C", "4 min")]
    b += tx(14, 182, "× 25", 13, PURD, 700)
    for k, (temp, dur) in enumerate(prog):
        x = 70 + k * 116
        b += f'<rect x="{x}" y="162" width="104" height="48" rx="12" fill="{PAPER}" stroke="{LINE}" stroke-width="1.5"/>' + tx(x + 52, 183, temp, 14.5, INK, 700, "middle") + tx(x + 52, 201, dur, 12.5, MUTED, 500, "middle")
    return svg(420, 216, b, "BigDye master mix for eight samples plus one, with the cycling program")


def plate():
    cols, rows, c, x0, y0 = 12, 8, 38, 44, 34
    waiting = {(1, 9), (1, 10), (1, 11)}
    b = f'<rect x="8" y="8" width="{x0 + cols * c + 4}" height="{y0 + rows * c + 2}" rx="18" fill="{PAPER}" stroke="{INK}" stroke-width="2.5"/>'
    for i in range(cols):
        b += tx(x0 + i * c + c / 2, 28, str(i + 1), 11, MUTED, 600, "middle")
    for r in range(rows):
        b += tx(27, y0 + r * c + c / 2 + 4, "ABCDEFGH"[r], 11, MUTED, 600, "middle")
        for i in range(cols):
            x, y = x0 + i * c + c / 2, y0 + r * c + c / 2
            if r < 2 and (r, i) in waiting:
                b += f'<circle cx="{x}" cy="{y}" r="14" fill="#fff4e0" stroke="{AMB}" stroke-width="2" stroke-dasharray="4 3.5"/>' + tx(x, y + 5, "?", 14, "#a9700c", 700, "middle")
            elif r < 2:
                b += f'<circle cx="{x}" cy="{y}" r="14" fill="#d9e8df" stroke="{GRN}" stroke-width="2"/>'
                b += f'<path d="M{x - 6} {y}l4.5 4.5l7.5 -8.5" fill="none" stroke="#11503f" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
            else:
                b += f'<circle cx="{x}" cy="{y}" r="13" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>'
    sx, sy = x0 + 2 * c + c / 2, y0 + c / 2
    b += f'<circle cx="{sx}" cy="{sy}" r="18.5" fill="none" stroke="{PUR}" stroke-width="3.5"/>'
    b += f'<path d="M{sx} {sy + 20}V150" stroke="{PUR}" stroke-width="2.5"/>'
    b += f'<rect x="{sx - 70}" y="150" width="300" height="74" rx="16" fill="#fff" stroke="{PUR}" stroke-width="2.5"/>'
    b += tx(sx - 50, 180, "A3 · clone 3", 18, INK, 700) + tx(sx - 50, 204, "pCAG-hyg · M13-F · A03_clone3_M13F.ab1", 12.5, MUTED, 500)
    lx = 44
    b += f'<circle cx="{lx + 8}" cy="372" r="8" fill="#d9e8df" stroke="{GRN}" stroke-width="2"/>' + tx(lx + 24, 377, "", 13.5, INK, 500, tri=("file is back", "文件回来了", "ファイルあり"))
    b += f'<circle cx="{lx + 158}" cy="372" r="8" fill="#fff4e0" stroke="{AMB}" stroke-width="2" stroke-dasharray="3.5 3"/>' + tx(lx + 174, 377, "", 13.5, INK, 500, tri=("still waiting", "还没回来", "まだ待ち"))
    return svg(516, 390, b, "A 96-well sequencing plate: wells with a file ticked, wells still waiting dashed, one well opened")


def clone():
    b = f'<rect x="6" y="6" width="300" height="68" rx="16" fill="#fff" stroke="{LINE}" stroke-width="2"/>' + _ic("plasmid", 18, 16)
    b += tx(80, 36, "", 12.5, MUTED, 500, tri=("Plasmid", "质粒", "プラスミド")) + tx(80, 58, "pCAG-hyg", 17, INK, 700)
    b += f'<path d="M42 74V128H70" fill="none" stroke="{GRN}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
    b += f'<rect x="72" y="92" width="340" height="96" rx="16" fill="{MINT}" stroke="{GRN}" stroke-width="2.5"/>' + _ic("plasmid", 86, 104)
    b += tx(148, 124, "", 12.5, "#11503f", 600, tri=("New plasmid", "新质粒", "新しいプラスミド")) + tx(148, 146, "pCAG-hyg clone 3", 17, INK, 700)
    b += tx(88, 174, "", 12.5, "#11503f", 500, tri=("Sequencing · A3 · 99.8% · Note 12-28", "测序 · A3 · 99.8% · 笔记 12-28", "シーケンス · A3 · 99.8% · ノート 12-28"))
    b += f'<circle cx="388" cy="116" r="13" fill="{GRN}"/><path d="M381 116l5 5l8 -9" fill="none" stroke="#fff" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(420, 196, b, "A clone that sequenced correctly saved as a new plasmid under its parent, with the evidence")


BIG = ("Results are back. No digging through notes.", "测序结果回来，不用翻笔记。", "結果が届いたら、ノートを探さない。")
CARDS = [
    ("ps-hero", align, ("Read against reference", "读到的，和参考序列对一对", "リードを参照配列と比較"),
     [("Identity, mismatches and indels, right where the peaks are", "一致率、错配、插入缺失，位置和峰图对得上", "一致率・ミスマッチ・挿入欠失を、ピークの位置で")]),
    ("ps-pick", reach, ("How far will this primer read?", "这条引物能读到哪", "このプライマーでどこまで読める？"),
     [("Pick a plasmid and a primer from the library; the read region is drawn before you send it", "质粒和引物从库里选，送样之前就画出能读清的范围", "プラスミドとプライマーを選ぶと、出す前に読める範囲を表示")]),
    ("ps-mix", mix, ("Reaction worked out", "反应配好了", "反応液を計算"),
     [("BigDye v3.1 recipes and program built in; save your own too", "内置 BigDye v3.1 的配方和程序，也能存自己的", "BigDye v3.1 のレシピとプログラムを内蔵、自分のレシピも保存")]),
    ("ps-plate", plate, ("Which well was which sample", "哪个孔是哪个样本", "どのウェルがどのサンプル"),
     [("File names matched to wells for you", "文件名自动对上孔位", "ファイル名からウェルを自動で照合", "ps-hl"),
      ("Open a well to see its sample, plasmid and primer, right beside the alignment", "点开一个孔，样本、质粒、引物都在，就在比对旁边", "ウェルを開くと、サンプル・プラスミド・プライマーがアライメントの横に")]),
    ("ps-digest", clone, ("Right clone? Save it as a plasmid", "测对了，存成质粒", "正しいクローンはプラスミドとして保存"),
     [("It sits under its parent with the evidence written down, ready for the next experiment", "挂在原质粒下面，证据一起记着，下次实验直接用", "元のプラスミドの下に、根拠と一緒に。次の実験でそのまま使えます")]),
]


def story(t, base=""):
    out = '<div class="ps">' + t(*BIG, tag="p", cls="ps-big") + '<div class="ps-grid">'
    for cls, draw, title, lines in CARDS:
        cap = t(*title, tag="b") + "".join(t(*ln[:3], cls=ln[3] if len(ln) > 3 else "") for ln in lines)
        out += f'<figure class="ps-card {cls}"><figcaption>{cap}</figcaption><div class="ps-art">{draw()}</div></figure>'
    return out + '</div></div>'
