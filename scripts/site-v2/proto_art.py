"""Drawn pictures for the Protocol page, nothing boxed inside the cards. Checked against the app: protocols.py (Summary /
Steps / Variable Fields / Notes, edit in place, PDF export), the 31 starter protocols in data/bio_coolab_basic_protocol_seed_library.txt,
protocol_library.py (Europe PMC: Bio-protocol, STAR Protocols, Nature Protocols, Current Protocols, JoVE, MethodsX…; CC BY / CC0
articles imported with their steps), protocol_rules.py (organise without AI, by the file's own headings) and protocol_ai.py (with
AI), reagent_links.py (a protocol "uses" a reagent when its text names it; NaOH = Sodium Hydroxide = 氢氧化钠, 36 alias groups),
protocol_discovery.py (repeated experiments in old notes, Pro), and the phone's src/protocols (edit, create, sync)."""
from story_art import tx, svg, INK, PUR, PURD, LAV, LAV2, MINT, GRN, GRNL, PAPER, MUTED
from slide_art import _lines

LINE = "#dfe7e1"


def _chip(x, y, name, loc):
    w = 34 + len(name) * 11.6 + len(loc) * 7.4
    return (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="38" rx="19" fill="{LAV}"/>'
            + tx(x + 14, y + 25, name, 17, PURD, 700) + tx(x + 26 + len(name) * 11.6, y + 25, loc, 13.5, MUTED, 500), w)


def _tube(cx, cy, fill, level=.5, pellet=False, k=1.0):
    """A microcentrifuge tube centred on cx, cy."""
    w, h = 22 * k, 62 * k
    x0, y0 = cx - w / 2, cy - h / 2
    body = f"M{x0:.1f} {y0:.1f}H{x0 + w:.1f}V{y0 + h * .55:.1f}L{cx:.1f} {y0 + h:.1f}L{x0:.1f} {y0 + h * .55:.1f}z"
    ly = y0 + h * (1 - level * .85)
    liquid = f"M{x0:.1f} {ly:.1f}H{x0 + w:.1f}V{y0 + h * .55:.1f}L{cx:.1f} {y0 + h:.1f}L{x0:.1f} {y0 + h * .55:.1f}z" if ly < y0 + h * .55 else f"M{x0 + w * .2:.1f} {y0 + h * .7:.1f}H{x0 + w * .8:.1f}L{cx:.1f} {y0 + h:.1f}z"
    out = f'<path d="{body}" fill="#fff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/><path d="{liquid}" fill="{fill}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    if pellet:
        out += f'<path d="M{cx - w * .22:.1f} {y0 + h * .8:.1f}H{cx + w * .22:.1f}L{cx:.1f} {y0 + h - 3:.1f}z" fill="{INK}"/>'
    return out + f'<path d="M{x0 - 5:.1f} {y0:.1f}H{x0 + w + 5:.1f}" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>'


def _step_icon(k, cx, cy):
    s = f'stroke="{INK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"'
    disc = f'<circle cx="{cx}" cy="{cy}" r="46" fill="{(LAV, MINT, LAV, MINT)[k]}"/>'
    if k == 0:   # resuspend: a tube with a pellet
        return disc + _tube(cx, cy + 2, LAV2, .5, pellet=True)
    if k == 1:   # lyse and mix: a tilted tube and a turning arrow
        return (disc + f'<g transform="rotate(-38 {cx} {cy})">{_tube(cx, cy + 2, GRNL, .6)}</g>'
                + f'<path d="M{cx + 16} {cy - 30}a30 30 0 0 1 16 34" fill="none" stroke="{GRN}" stroke-width="3.5" stroke-linecap="round"/><path d="M{cx + 36} {cy - 6}l-3 12l-11 -6" fill="none" stroke="{GRN}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>')
    if k == 2:   # spin: a rotor seen from above
        out = disc + f'<circle cx="{cx}" cy="{cy}" r="30" fill="#fff" {s}/><circle cx="{cx}" cy="{cy}" r="6" fill="{INK}"/>'
        import math
        for i in range(6):
            a = math.radians(i * 60)
            out += f'<circle cx="{cx + 19 * math.cos(a):.1f}" cy="{cy + 19 * math.sin(a):.1f}" r="5.5" fill="{PUR if i % 3 == 0 else "#fff"}" stroke="{INK}" stroke-width="2.2"/>'
        return out
    # wash: a tube and three drops
    return (disc + _tube(cx - 6, cy + 6, "#fff", .0, pellet=True)
            + "".join(f'<path d="M{cx + 18 + i * 9} {cy - 30 + i * 12}c-5 7 -5 11 0 11s5 -4 0 -11z" fill="{GRN}" fill-opacity=".8"/>' for i in range(2)))


def hero():
    b = tx(8, 44, "", 32, INK, 700, tri=("Plasmid miniprep", "质粒小提", "プラスミド ミニプレップ"))
    steps = [(("Resuspend", "重悬菌体", "再懸濁"), [("Tris", "BOX-002 · B3"), ("EDTA", "BOX-002 · B4")]),
             (("Lyse", "裂解", "溶菌"), [("NaOH", "BOX-005 · A1"), ("SDS", "BOX-005 · A2")]),
             (("Neutralise, spin", "中和，离心", "中和・遠心"), [("KOAc", "BOX-005 · A4")]),
             (("Wash", "洗沉淀", "洗浄"), [("Ethanol", "BOX-006 · D1")])]
    for k, (text, chips) in enumerate(steps):
        y = 78 + k * 134
        if k < 3:
            b += f'<path d="M62 {y + 100}V{y + 138}" stroke="{LAV2}" stroke-width="5" stroke-linecap="round"/>'
        b += _step_icon(k, 62, y + 50)
        b += f'<circle cx="24" cy="{y + 14}" r="17" fill="{PUR}" stroke="#fff" stroke-width="3"/>' + tx(24, y + 21, str(k + 1), 18, "#fff", 700, "middle")
        b += tx(136, y + 38, "", 26, INK, 600, tri=text)
        x = 136
        for name, loc in chips:
            c, w = _chip(x, y + 56, name, loc)
            b += c
            x += w + 12
    return svg(690, 612, b, "A protocol in four pictured steps; each step shows its reagents and the box they are stored in")


def builtin():
    b = tx(4, 92, "31", 104, PUR, 700)
    tags = ["1× PBS", "50× TAE", "10× TBE", "TE", "LB", "RIPA", "TBST", "Miniprep", "Total RNA", "BCA", "Bradford"]
    x, y = 150, 8
    for name in tags:
        w = 28 + len(name) * 10
        if x + w > 418:
            x, y = 150 if y < 60 else 4, y + 46
        b += f'<rect x="{x}" y="{y}" width="{w}" height="36" rx="18" fill="{PAPER}"/>' + tx(x + w / 2, y + 24, name, 15.5, INK, 600, "middle")
        x += w + 8
    return svg(420, 196, b, "Thirty-one starter protocols: common buffers, DNA, RNA and protein extraction, protein assays")


def search():
    b = f'<rect x="4" y="4" width="412" height="52" rx="26" fill="#fff" stroke="{PUR}" stroke-width="2.5"/>'
    b += f'<circle cx="34" cy="30" r="9" fill="none" stroke="{PUR}" stroke-width="3"/><path d="M41 37l7 7" stroke="{PUR}" stroke-width="3" stroke-linecap="round"/>' + tx(62, 38, "miniprep", 20, INK, 600)
    rows = [("Bio-protocol", "CC BY", True), ("STAR Protocols", "CC BY", True), ("Nature Protocols", "", False)]
    for k, (journal, lic, open_) in enumerate(rows):
        y = 76 + k * 70
        if k:
            b += f'<path d="M4 {y - 8}H416" stroke="{LINE}" stroke-width="2"/>'
        b += _lines(6, y + 4, ((230, 200, 216)[k],), 16, 11, first="#c9d3cc")
        b += tx(6, y + 44, journal, 15.5, PURD, 600)
        if lic:
            b += f'<rect x="{18 + len(journal) * 8.6:.0f}" y="{y + 27}" width="62" height="24" rx="12" fill="{MINT}"/>' + tx(49 + len(journal) * 8.6, y + 44, lic, 12.5, "#11503f", 700, "middle")
        if open_:
            b += f'<rect x="286" y="{y + 6}" width="130" height="38" rx="19" fill="{GRN}"/>' + tx(351, y + 31, "", 14, "#fff", 600, "middle", tri=("Import steps", "连步骤导入", "手順ごと取込"))
        else:
            b += tx(416, y + 31, "", 14, MUTED, 500, "end", tri=("title and link", "标题和链接", "タイトルとリンク"))
    return svg(420, 286, b, "Searching public protocol journals; open-licence articles import with their steps")


def organise():
    b = f'<path d="M22 8H112l38 38V214a14 14 0 0 1 -14 14H22a14 14 0 0 1 -14 -14V22a14 14 0 0 1 14 -14z" fill="{PAPER}"/><path d="M112 8V46H150z" fill="#d3dcd6"/>'
    b += f'<rect x="26" y="32" width="58" height="26" rx="7" fill="#c8444a"/>' + tx(55, 51, "PDF", 15, "#fff", 700, "middle")
    b += _lines(26, 80, (104, 88, 98, 72, 94, 80, 100), 18, 9, first="#c9d3cc")
    b += f'<path d="M176 118H226" stroke="{GRN}" stroke-width="7" stroke-linecap="round"/><path d="M210 100l18 18l-18 18" fill="none" stroke="{GRN}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    secs = [(("Materials", "材料", "材料"), (150, 120)), (("Steps", "步骤", "手順"), (170, 150, 136)), (("Notes", "注意", "注意"), (140,))]
    y = 14
    for name, ws in secs:
        b += f'<rect x="262" y="{y}" width="8" height="{24 + len(ws) * 18}" rx="4" fill="{PUR}"/>' + tx(284, y + 18, "", 18, PURD, 700, tri=name)
        b += _lines(284, y + 30, ws, 18, 9, first="#c9d3cc")
        y += 44 + len(ws) * 18
    b += f'<rect x="500" y="40" width="176" height="46" rx="23" fill="{MINT}"/>' + tx(588, 70, "", 17, "#11503f", 600, "middle", tri=("no AI", "不用 AI", "AI 不要"))
    b += tx(588, 108, "", 13, MUTED, 500, "middle", tri=("split by its own headings", "按文件自己的标题拆", "文書の見出しで分割"))
    b += f'<rect x="500" y="136" width="176" height="46" rx="23" fill="{LAV}" stroke="{PUR}" stroke-width="2"/>' + tx(588, 166, "", 17, PURD, 600, "middle", tri=("needs AI", "要用 AI", "AI を使用"))
    b += tx(588, 204, "", 13, MUTED, 500, "middle", tri=("tidy, ask, rewrite", "整理、追问、改写", "整理・質問・書き換え"))
    return svg(690, 236, b, "A PDF split into materials, steps and notes, with or without AI")


def discover():
    b = ""
    days = ["11-02", "11-19", "12-05"]
    for k, d in enumerate(days):
        y = 10 + k * 66
        b += tx(6, y + 20, d, 15, MUTED, 600) + tx(64, y + 20, "PCR", 18, INK, 700) + _lines(64, y + 34, ((110, 96, 104)[k],), 14, 9, first="#c9d3cc")
        b += f'<path d="M186 {y + 22}C220 {y + 22} 216 98 250 98" fill="none" stroke="{LAV2}" stroke-width="4" stroke-linecap="round"/>'
    b += f'<path d="M238 86l14 12l-14 12" fill="none" stroke="{PUR}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
    b += f'<rect x="270" y="30" width="8" height="140" rx="4" fill="{PUR}"/>' + tx(292, 52, "", 19, PURD, 700, tri=("Protocol draft", "Protocol 草稿", "プロトコル下書き"))
    for k, w in enumerate((112, 96, 104, 84)):
        y = 76 + k * 26
        b += f'<circle cx="300" cy="{y + 5}" r="7" fill="{LAV2}"/>' + _lines(318, y, (w,), 14, 10, first="#c9d3cc")
    return svg(430, 206, b, "Three similar old notes gathered into one protocol draft")


def sync():
    def page(x, y, s):
        out = f'<rect x="{x}" y="{y}" width="{90 * s:.0f}" height="{11 * s:.0f}" rx="{5.5 * s:.1f}" fill="{PUR}"/>'
        for k in range(3):
            yy = y + (26 + k * 24) * s
            out += f'<circle cx="{x + 7 * s:.1f}" cy="{yy + 5 * s:.1f}" r="{6 * s:.1f}" fill="{PUR}" fill-opacity=".8"/><rect x="{x + 20 * s:.1f}" y="{yy:.1f}" width="{(84, 70, 78)[k] * s:.0f}" height="{9 * s:.0f}" rx="{4.5 * s:.1f}" fill="{LINE}"/>'
        return out
    b = f'<rect x="20" y="12" width="300" height="190" rx="14" fill="#fff" stroke="{INK}" stroke-width="3"/><path d="M0 214H340" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    b += page(46, 40, 1.55)
    b += f'<rect x="470" y="0" width="124" height="218" rx="22" fill="#fff" stroke="{INK}" stroke-width="3"/><rect x="512" y="10" width="40" height="7" rx="3.5" fill="{INK}"/>'
    b += page(486, 48, .88)
    b += (f'<path d="M362 96H448" stroke="{GRN}" stroke-width="4" stroke-linecap="round"/><path d="M438 86l10 10l-10 10" fill="none" stroke="{GRN}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
          f'<path d="M448 128H362" stroke="{PUR}" stroke-width="4" stroke-linecap="round"/><path d="M372 118l-10 10l10 10" fill="none" stroke="{PUR}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    return svg(600, 222, b, "The same protocol on the computer and on the phone")


BIG = ("Every reagent in your protocol, and where it is.", "Protocol 里写到的试剂，都知道放在哪。", "プロトコルに出てくる試薬が、どこにあるかまで。")
CARDS = [
    ("ps-hero", hero, ("The protocol knows your freezer", "Protocol 认得你的库", "プロトコルがライブラリとつながる"),
     [("Matched for you, nothing to link by hand", "试剂自动对上，不用手动关联", "試薬を自動で照合、手作業のリンクは不要", "ps-hl"),
      ("Reagents, plasmids and primers named in the text show up with their box. Write NaOH and it still finds Sodium Hydroxide in your library", "文字里写到的试剂、质粒、引物，都带着所在的盒子列出来。写 NaOH，也认得库里的 Sodium Hydroxide", "本文に出てくる試薬・プラスミド・プライマーを、箱の場所つきで表示。NaOH と書いても、ライブラリの Sodium Hydroxide に一致")]),
    ("ps-pick", builtin, ("31 protocols to start from", "内置 31 个常用方案", "すぐ使える 31 のプロトコル"),
     [("Common buffers, DNA, RNA and protein extraction, protein assays. Edit any of them into your own", "常用溶液配方，DNA、RNA、蛋白提取，蛋白定量。每一个都能改成自己的", "よく使うバッファー、DNA・RNA・タンパク質抽出、タンパク質定量。どれも自分用に編集できます")]),
    ("ps-mix", search, ("Search public protocols", "搜公共方案库", "公開プロトコルを検索"),
     [("Bio-protocol, STAR Protocols, Nature Protocols, JoVE and more, through Europe PMC", "Bio-protocol、STAR Protocols、Nature Protocols、JoVE 等，通过 Europe PMC 搜", "Bio-protocol・STAR Protocols・Nature Protocols・JoVE などを Europe PMC で検索")]),
    ("ps-plate", organise, ("A file, tidied into a protocol", "一份文件，整理成 Protocol", "ファイルをプロトコルに整理"),
     [("Two ways. Without AI it never adds a word; with AI it still uses only what the file says", "两条路。不用 AI 的一句不添；用 AI 的也只用原文，不替你补体积和时间", "方法は 2 つ。AI なしでは一語も足しません。AI ありでも原文だけを使います")]),
    ("ps-digest", discover, ("Find what you keep repeating", "从旧笔记里找出你常做的实验", "繰り返している実験を見つける"),
     [("Pro", "Pro", "Pro", "ps-pro"),
      ("Experiments you ran again and again in old notes become a protocol draft", "旧笔记里一遍遍做过的实验，整理成一份 Protocol 草稿", "過去のノートで繰り返した実験を、プロトコルの下書きに")]),
    ("ps-sync", sync, ("Computer and phone, in sync", "电脑和手机同步", "PC とスマホで同期"),
     [("Read it at the bench, fix a step on your phone. The computer keeps the earlier versions", "在实验台上看，手机上改一步。电脑上留着之前的版本", "ベンチで読み、スマホで手順を修正。以前の版は PC に残ります")]),
]


def story(t, base=""):
    out = '<div class="ps ps-proto">' + t(*BIG, tag="p", cls="ps-big") + '<div class="ps-grid">'
    for cls, draw, title, lines in CARDS:
        cap = t(*title, tag="b") + "".join(t(*ln[:3], cls=ln[3] if len(ln) > 3 else "") for ln in lines)
        out += f'<figure class="ps-card {cls}"><figcaption>{cap}</figcaption><div class="ps-art">{draw()}</div></figure>'
    return out + '</div></div>'
