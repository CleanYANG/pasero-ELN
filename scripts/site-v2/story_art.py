"""Hand-drawn pictures for the story pages (computer only), in the Pasero palette. Drawn after the app's own screens."""
INK, PUR, PURD, LAV, LAV2, MINT, GRN, GRNL, PAPER, MUTED = "#14241f", "#7658b0", "#4c3c78", "#efe7fa", "#e3d5f7", "#e3f1ea", "#16876c", "#78d2aa", "#f4f7f3", "#56655d"
F = "font-family=\"'DM Sans','Noto Sans SC',sans-serif\""


def tx(x, y, s, size=14, fill=INK, w=500, anchor="start", tri=None):
    d = f' data-en="{tri[0]}" data-zh="{tri[1]}" data-ja="{tri[2]}"' if tri else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}" {F}{d}>{tri[0] if tri else s}</text>'


def svg(w, h, body, label):
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg">{body}</svg>'


def freezer():
    b = f'<rect x="40" y="16" width="340" height="420" rx="26" fill="{MINT}" stroke="{INK}" stroke-width="3"/>'
    b += f'<rect x="62" y="38" width="296" height="398" rx="14" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
    b += f'<rect x="250" y="52" width="92" height="30" rx="8" fill="{INK}"/>' + tx(296, 73, "−20 °C", 15, GRNL, 700, "middle")
    b += tx(84, 74, "F1", 22, INK, 700)
    def box(x, y, code, on=True):
        return (f'<rect x="{x}" y="{y}" width="104" height="54" rx="8" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'
                f'<rect x="{x}" y="{y}" width="104" height="16" rx="8" fill="{MINT}" stroke="{INK}" stroke-width="2"/>'
                f'<rect x="{x + 12}" y="{y + 24}" width="80" height="22" rx="6" fill="{PUR}"/>' + tx(x + 52, y + 40, code, 12.5, "#fff", 700, "middle"))
    def slot(x, y):
        return (f'<rect x="{x}" y="{y}" width="46" height="46" rx="10" fill="none" stroke="{PUR}" stroke-width="2" stroke-dasharray="6 5"/>'
                + tx(x + 23, y + 31, "+", 24, PUR, 500, "middle"))
    ys = [100, 190, 280, 370]
    for k, y in enumerate(ys):
        b += tx(78, y + 48, str(k + 1), 14, MUTED, 600)
        b += f'<path d="M62 {y + 70}H358" stroke="{INK}" stroke-width="2.5"/>'
    b += box(100, ys[0] + 8, "BOX-001") + slot(216, ys[0] + 14)
    b += box(100, ys[1] + 8, "BOX-002") + box(214, ys[1] + 8, "BOX-003")
    b += box(100, ys[2] + 8, "BOX-004") + slot(216, ys[2] + 14)
    b += slot(100, ys[3] + 14)
    return svg(420, 440, b, "A freezer with numbered boxes on its shelves")


def box():
    cols, rows, c, x0, y0 = 10, 10, 52, 76, 108
    b = f'<rect x="20" y="52" width="620" height="636" rx="22" fill="{MINT}" stroke="{INK}" stroke-width="3"/>'
    b += f'<rect x="40" y="12" width="124" height="34" rx="9" fill="{PUR}"/>' + tx(102, 35, "BOX-001", 16, "#fff", 700, "middle")
    b += tx(180, 35, "F1 −20 °C · ", 15, MUTED, 500) + tx(262, 35, "", 15, MUTED, 500, tri=("shelf 1", "第 1 层", "1 段目"))
    b += f'<circle cx="52" cy="84" r="7" fill="{INK}"/>'
    for i in range(cols):
        b += tx(x0 + i * (c + 4) + c / 2, 90, str(i + 1), 13, MUTED, 600, "middle")
    O, B = "#e0862f", "#3d7ebf"
    tubes = {(0, 0): (PUR, "pCAG"), (0, 1): (PUR, "pGL3"), (0, 2): (PUR, "pX330"), (0, 3): (PUR, ""), (0, 5): (GRN, "293T"), (0, 6): (GRN, ""), (0, 7): (GRN, ""),
             (1, 0): (O, "Tris"), (1, 1): (O, "EDTA"), (1, 2): (O, ""), (1, 4): (B, "CMV-F"), (1, 5): (B, "CMV-R"), (1, 8): (PUR, ""),
             (2, 0): (GRN, "TM3"), (2, 1): (GRN, ""), (2, 2): (GRN, ""), (2, 6): (PUR, "pUC19"), (2, 7): (PUR, ""),
             (3, 2): (O, ""), (3, 3): (B, "M13-F"), (3, 4): (B, "M13-R"), (3, 8): (GRN, "HeLa"), (3, 9): (GRN, ""),
             (4, 0): (PUR, ""), (4, 1): (PUR, ""), (4, 5): (O, "PBS"), (5, 3): (GRN, ""), (5, 4): (GRN, ""), (5, 7): (B, ""),
             (6, 0): (B, "T7"), (6, 1): (B, "SP6"), (6, 6): (PUR, ""), (7, 2): (PUR, ""), (7, 8): (O, ""), (8, 0): (GRN, ""), (8, 5): (PUR, "")}
    for r in range(rows):
        b += tx(52, y0 + r * (c + 4) + c / 2 + 5, "ABCDEFGHIJ"[r], 13, MUTED, 600, "middle")
        for i in range(cols):
            x, y = x0 + i * (c + 4), y0 + r * (c + 4)
            sel = (r, i) == (0, 0)
            b += f'<rect x="{x}" y="{y}" width="{c}" height="{c}" rx="10" fill="#fff" stroke="{INK if sel else "#c9d8cf"}" stroke-width="{3 if sel else 1.5}"/>'
            if (r, i) in tubes:
                col, name = tubes[(r, i)]
                b += f'<circle cx="{x + c / 2}" cy="{y + c / 2}" r="20" fill="{col}"/>'
                if name:
                    b += tx(x + c / 2, y + c / 2 + 4, name, 10 if len(name) > 4 else 11.5, "#fff", 700, "middle")
            else:
                b += f'<circle cx="{x + c / 2}" cy="{y + c / 2}" r="12" fill="{MINT}"/>'
    return svg(660, 700, b, "A whole freezer box of 100 cells: one tube per cell, cap colours by kind")


def _ic(kind, x, y):
    """A 48px picture for one kind of material, top-left at x,y."""
    if kind == "plasmid":
        return (f'<rect x="{x}" y="{y}" width="48" height="48" rx="12" fill="{LAV}"/>'
                f'<circle cx="{x + 24}" cy="{y + 24}" r="14" fill="none" stroke="{PUR}" stroke-width="3.5"/>'
                f'<path d="M{x + 24} {y + 10}a14 14 0 0 1 13.3 9.7" fill="none" stroke="{GRN}" stroke-width="7" stroke-linecap="butt"/>'
                f'<path d="M{x + 12} {y + 31}l-4 -1" stroke="{PURD}" stroke-width="3" stroke-linecap="round"/>')
    if kind == "cell":
        return (f'<rect x="{x}" y="{y}" width="48" height="48" rx="12" fill="{MINT}"/>'
                f'<path d="M{x + 9} {y + 26}c-2 -9 6 -17 15 -16c9 0 17 5 16 14c0 9 -8 15 -17 15c-7 0 -13 -5 -14 -13z" fill="#fff" stroke="{GRN}" stroke-width="3" stroke-linejoin="round"/>'
                f'<circle cx="{x + 26}" cy="{y + 25}" r="6" fill="{GRN}"/><circle cx="{x + 16}" cy="{y + 21}" r="1.8" fill="{GRNL}"/><circle cx="{x + 19}" cy="{y + 32}" r="1.8" fill="{GRNL}"/>')
    return (f'<rect x="{x}" y="{y}" width="48" height="48" rx="12" fill="#e4eef8"/>'
            f'<path d="M{x + 9} {y + 20}H{x + 39}" stroke="#3d7ebf" stroke-width="3.5" stroke-linecap="round"/>'
            f'<path d="M{x + 39} {y + 20}l-7 -6" stroke="#3d7ebf" stroke-width="3.5" stroke-linecap="round"/>'
            f'<path d="M{x + 14} {y + 20}v9M{x + 21} {y + 20}v9M{x + 28} {y + 20}v9M{x + 35} {y + 20}v9" stroke="#3d7ebf" stroke-width="2.5" stroke-linecap="round"/>'
            f'<path d="M{x + 9} {y + 33}H{x + 39}" stroke="#b9cfe6" stroke-width="3.5" stroke-linecap="round"/>')



def tracking():
    W, left, cw, top, rh = 1040, 258, 97, 64, 92
    days = ["25", "26", "27", "28", ("Today", "今天", "今日"), "30", "31", "01/01"]
    b = f'<rect x="10" y="10" width="{W - 20}" height="420" rx="18" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'
    b += f'<rect x="{left + 4 * cw}" y="{top}" width="{cw}" height="366" fill="{LAV}"/>'
    b += tx(34, 46, "", 14, MUTED, 600, tri=("Material", "材料", "材料"))
    for k, d in enumerate(days):
        x = left + k * cw + cw / 2
        b += tx(x, 46, "", 14, PURD, 700, "middle", tri=d) if isinstance(d, tuple) else tx(x, 46, d, 14, MUTED, 500, "middle")
    b += f'<path d="M10 {top}H{W - 10}" stroke="{INK}" stroke-width="2"/><path d="M{left} {top}V430" stroke="#dfe7e1" stroke-width="1.5"/>'
    rows = [("plasmid", ("Plasmid", "质粒", "プラスミド"), "let-7b/c-gRNA", [(1, GRN, ("Transform", "转化", "形質転換")), (3, GRN, ("Miniprep", "提质粒", "ミニプレップ")), (4, PUR, ("Sanger", "测序", "シーケンス"))]),
            ("cell", ("Cell", "细胞", "細胞"), "293T / HEK293T", [(0, PUR, ("Thaw", "复苏", "融解")), (2, PUR, ("Passage", "传代", "継代")), (4, GRN, ("Transfect", "转染", "導入")), (6, None, ("Passage", "传代", "継代"))]),
            ("cell", ("Cell", "细胞", "細胞"), "TM3", [(1, PUR, ("Passage", "传代", "継代")), (3, PUR, ("Freeze", "冻存", "凍結"))]),
            ("primer", ("Primer", "引物", "プライマー"), "CMV-F", [(2, GRN, ("PCR", "PCR", "PCR")), (4, PUR, ("Sanger", "测序", "シーケンス"))])]
    for r, (pic, kind, name, events) in enumerate(rows):
        y = top + r * rh
        if r:
            b += f'<path d="M10 {y}H{W - 10}" stroke="#dfe7e1" stroke-width="1.5"/>'
        b += _ic(pic, 30, y + 22) + tx(92, y + 38, "", 12.5, MUTED, 500, tri=kind) + tx(92, y + 60, name, 17, INK, 700)
        xs = [left + d * cw + cw / 2 for d, _, _ in events]
        b += f'<path d="M{xs[0]} {y + 46}H{xs[-1]}" stroke="#c9d8cf" stroke-width="2.5"/>'
        for (d, col, lab), x in zip(events, xs):
            if col is None:
                b += f'<rect x="{x - 40}" y="{y + 30}" width="80" height="32" rx="9" fill="#fff" stroke="{PUR}" stroke-width="2" stroke-dasharray="6 5"/>' + tx(x, y + 51, "", 12.5, PURD, 600, "middle", tri=lab)
            else:
                fill, ink = (MINT, "#11503f") if col == GRN else (LAV2, PURD)
                b += f'<rect x="{x - 40}" y="{y + 30}" width="80" height="32" rx="9" fill="{fill}" stroke="{col}" stroke-width="2"/>' + tx(x, y + 51, "", 12.5, ink, 600, "middle", tri=lab)
    return svg(W, 440, b, "A timeline of what each material was used for, day by day")
