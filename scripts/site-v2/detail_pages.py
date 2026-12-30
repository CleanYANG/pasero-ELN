"""官网功能详情页：一个模板 + 每一步的内容。素材只用 assests/shots 里已有的截图和手画封面。"""
import sys
sys.path.insert(0, "/home/claude/canvas")
import gen
import site_gen as SG
import tools_gen as TG
import story_art as ART
import seq_art as SEQ
import cell_art as CELL
import slide_art as SLIDE
from site_gen import t, header, page, shot_img
from gen import c_box, c_seq, c_plate, c_bars, c_slide, c_plasmid, c_bench, LAV, MINT

SOFT = "#f6f8f5"


A = "assests/feature/"


def story(p):
    """Picture story (12-29): blocks of cropped screenshots on soft brand tints, a few words under each. Desktop and phone."""
    out = ""
    for blk in p["story"]:
        out += f'<section class="fs-blk fs-role-{blk.get("role", "plain")}">' + '<div class="fs-head">' + (t(*blk["big"], tag="p", cls="fs-big") if blk.get("big") else "") + t(*blk["h"], tag="h2") + t(*blk["sub"], tag="p") + '</div><div class="fs-grid">'
        for tile in blk["tiles"]:
            imgs = ""
            ZH = p.get("zh", ())
            JA = p.get("ja", ())
            for img in tile["imgs"]:
                name, mobile = (img, None) if isinstance(img, str) else img
                base = f'{A}{p["dir"]}/'
                plain = ' class="fs-plain"' if name == "sheedy" else ""
                zh = (f' data-src-zh="{base}{name}.zh.webp"' if name in ZH else "") + (f' data-src-ja="{base}{name}.ja.webp"' if name in JA else "")
                alt = f'alt="{tile["title"][0]}" data-en-alt="{tile["title"][0]}" data-zh-alt="{tile["title"][1]}" data-ja-alt="{tile["title"][2]}"'
                tag = f'<img{plain} src="{base}{name}.webp" data-src-en="{base}{name}.webp"{zh} {alt} loading="lazy">'
                if mobile:
                    mzh = (f' data-srcset-zh="{base}{mobile}.zh.webp"' if mobile in ZH else "") + (f' data-srcset-ja="{base}{mobile}.ja.webp"' if mobile in JA else "")
                    tag = f'<picture><source media="(max-width:899px)" srcset="{base}{mobile}.webp" data-srcset-en="{base}{mobile}.webp"{mzh}>{tag}</picture>'
                imgs += tag
            if tile.get("art"):  # computer only: our own drawing instead of the screenshot (CSS swaps them)
                imgs += f'<div class="fs-art">{tile["art"]()}</div>'
            pair = " fs-pair" if tile.get("pair") else ""
            out += (f'<figure class="fs-tile fs-{tile["span"]}"><div class="fs-stage{pair}" style="background:{blk["color"]}">{imgs}</div>'
                    '<figcaption>' + t(*tile["title"], tag="b") + "".join(t(*c, cls="fs-chip") for c in tile["chips"]) + '</figcaption></figure>')
        out += '</div></section>'
    return '<div class="fs-story">' + out + '</div>'


def build(p):
    gal = p["gallery"]
    slides = "".join(f'<figure class="fd-slide" id="g{k + 1}">{shot_img(s, a)}</figure>' for k, (s, a) in enumerate(gal))
    thumbs = "".join(f'<button type="button" class="fd-thumb" data-go="{k + 1}" aria-label="Image {k + 1}"'
                     + (' aria-current="true"' if k == 0 else '') + f'>{shot_img(s, a)}</button>' for k, (s, a) in enumerate(gal))
    chips = "".join(t(*c, cls="fd-chip" + (" fd-chip-g" if i == 0 else "")) for i, c in enumerate(p["chips"]))
    secs = ""
    for h, para, media in p["sections"]:
        if media is None:
            fig = ""
        elif media[0] == "shot":
            fig = f'<div class="fd-sec-media">{shot_img(media[1], ("Screenshot: " + h[0], "截图：" + h[1], "画面：" + h[2]))}</div>'
        else:
            fig = (f'<div class="fd-sec-media fd-sec-draw">'
                   + gen.svg(media[1](), SOFT, h[0], 180, 135, "display:block;width:100%;height:auto;max-height:260px") + '</div>')
        secs += f'<section class="fd-sec">{fig}<div class="fd-sec-text">' + t(*h, tag="h2") + t(*para, tag="p") + '</div></section>'
    nxt_href, nxt = p["next"]
    num = p["num"]
    num_html = f'<span class="fd-num-s" aria-hidden="true">{num}</span>' if num else ''
    body = (header() + f'<main class="fd-detail{" fd-nogallery" if p.get("story") or p.get("drawn") else ""}{" fd-pstory" if p.get("drawn") else ""}">'
            '<div class="fd-back"><a href="features.html" aria-label="Back to features">'
            '<svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></a>'
            + t(*p["feat"], cls="fd-back-title") + '</div>'
            + ('' if p.get("story") or p.get("drawn") else '<div class="fd-media"><div class="fd-gallery"><div class="fd-slides" id="fd-slides">' + slides + '</div>'
            f'<span class="fd-count" id="fd-count">1 / {len(gal)}</span></div>'
            '<div class="fd-thumbs">' + thumbs + '</div></div>')
            + '<div class="fd-head"><div class="fd-head-row">' + num_html + t(*p["title"], tag="h1") + '</div>'
            + t(*p["feat"], cls="fd-feat fd-feat-l")
            + t(*p["lead"], tag="p", cls="fd-lead")
            + f'<div class="fd-chips">{chips}</div>'
            + '<div class="fd-head-cta"><a href="download.html" class="fd-cta-dl">' + t("Free download", "免费下载", "無料ダウンロード") + '</a>'
            + f'<a href="{nxt_href}" class="fd-cta-next">'
            + t("Next: " + nxt[0] + " →", "下一个功能：" + nxt[1] + " →", "次へ：" + nxt[2] + " →") + '</a></div></div>'
            + (p["drawn"](t, f'{A}{p.get("dir", "")}/') if p.get("drawn") else story(p) if p.get("story") else
               '<div class="fd-body">' + t("Feature details", "功能详情", "機能の詳細", tag="p", cls="fd-body-label") + secs + '</div>')
            + '</main>'
            '<nav class="fd-bar" aria-label="Page actions">'
            '<a href="features.html" class="fd-bar-home"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 11l9-7 9 7v9H3z"/></svg>'
            + t("Home", "首页", "ホーム") + '</a>'
            f'<a href="{nxt_href}" class="fd-bar-next">' + t("Next feature →", "下一个功能 →", "次の機能 →", cls="fd-bar-k")
            + t(*nxt, cls="fd-bar-v") + '</a>'
            '<a href="download.html" class="fd-bar-dl">' + t("Free download", "免费下载", "無料ダウンロード") + '</a></nav>')
    return page(p["feat"][0] + " — Pasero", p["lead"][0], body)


def G(slot, en, zh, ja):
    return (slot, (en, zh, ja))


PAGES = {
    "feature-materials.html": dict(
        dir="materials", drawn=ART.mat_story, zh=("freezer", "tube", "label", "sheedy", "search", "search-m", "tracking", "tracking-m"), ja=("tube", "label", "tracking", "tracking-m"),
        story=[
            dict(big=("Every tube has a place.", "每一管，都有位置。", "すべてのチューブに、場所を。"), h=("Put it in", "放进去", "入れる"), sub=("Freezers, boxes, one tube per cell", "冰箱、盒子、一格一管", "冷凍庫・箱・1 マス 1 本"), color="#E9F4EE", role="hero", tiles=[
                dict(span=5, imgs=["freezer"], art=ART.freezer, title=("Freezers", "冰箱", "冷凍庫"),
                     chips=[("Shelf by shelf, boxes by number", "冰箱分层，盒子按编号放", "段ごとに、箱は番号順"), ("Tap + on an empty spot to add a box", "空位点 + 加盒子", "空きの + で箱を追加")]),
                dict(span=7, imgs=["box-m"], art=ART.box, title=("Boxes", "盒子", "箱"),
                     chips=[("One tube per cell, cap colour at a glance", "一格一管，管盖颜色一眼认", "1 マス 1 本、キャップの色でわかる"), ("The dot marks A1", "黑点 = A1，盒子不拿反", "黒点が A1")])]),
            dict(big=("Take it out. It keeps count.", "拿出来用，它替你记着。", "取り出すたび、記録が残る。"), h=("Take it out", "拿出来", "取り出す"), sub=("Each tube's label and history", "每一管的标签和历史", "1 本ごとのラベルと履歴"), color="#F1ECFA", role="cards", tiles=[
                dict(span=5, imgs=["tube"], title=("Each tube", "每一管", "1 本ごと"),
                     chips=[("Date in and freeze–thaws kept for you", "放进日期、冻融次数自动记", "入れた日と凍結融解の回数を記録"), ("Take out and use, or used up, in one tap", "取出使用 / 用完，点一下", "取り出す・使い切るをワンタップ")]),
                dict(span=7, imgs=["label"], title=("Label", "标签", "ラベル"),
                     chips=[("Concentration, date, maker, cap colour", "浓度、日期、谁做的、管盖颜色", "濃度・日付・作成者・キャップの色"), ("Filled in from the plasmid, frozen cells or reagent", "从质粒、冻存、试剂自动带出来", "プラスミド・凍結細胞・試薬から自動入力")])]),
            dict(big=("Just ask Sheedy.", "问 Sheedy 一句就够了。", "Sheedy に聞くだけ。"), h=("Find it", "找得到", "見つける"), sub=("Ask Sheedy for a name", "问 Sheedy 一个名字", "Sheedy に名前を聞く"), color="#FFF6D8", role="strip", tiles=[
                dict(span=12, pair=True, imgs=["sheedy", ("search", "search-m")], title=("Sheedy search", "Sheedy 搜索", "Sheedy 検索"),
                     chips=[("Ask for a name, like TM3", "问一个名字，比如 TM3", "TM3 のように名前で聞く"), ("Notes, plasmids and frozen cells come up together, by year", "笔记、质粒、冻存细胞一起找出来，按年份分好", "ノート・プラスミド・凍結細胞をまとめて、年ごとに")])]),
            dict(big=("See where it went.", "这一管，用在了哪。", "どこで使ったか、ひと目で。"), h=("See where it went", "用在哪", "どこで使ったか"), sub=("Material tracking, back to step 1", "材料追踪，回到第 1 步", "材料の追跡、ステップ 1 へ"), color="#E9F4EE", role="cards", tiles=[
                dict(span=12, imgs=[("tracking", "tracking-m")], art=ART.tracking, title=("Material tracking", "材料追踪", "材料の追跡"),
                     chips=[("Which day and which experiment used it", "这管用在哪天、哪个实验", "いつ・どの実験で使ったか"), ("Tap a point to open that note", "点一下打开那条笔记", "点をタップでノートを開く")])]),
        ],
        num=1, title=("Find your materials", "找材料做实验", "材料を探す"),
        feat=("Materials library", "材料库", "材料ライブラリ"),
        lead=("Plasmids, primers, reagents and cells in one library, and which freezer box each tube is in.",
              "质粒、引物、试剂、细胞放在一个库里，每一管放在哪个冰箱哪个盒子都记着。",
              "プラスミド、プライマー、試薬、細胞をひとつのライブラリに。どの冷凍庫のどの箱にあるかも記録。"),
        chips=[("Computer + phone", "电脑 + 手机", "PC + スマホ")],
        gallery=[G("d-db-libraries", "Libraries for protocols, reagents and cells", "方案、试剂、细胞库", "プロトコル・試薬・細胞のライブラリ"),
                 G("d-plasmid-library", "Plasmid library", "质粒库", "プラスミドライブラリ"),
                 G("m-reagent-safety", "Reagent safety information on the phone", "手机上的试剂安全信息", "スマホの試薬安全情報")],
        sections=[
            (("Everything in one library", "所有材料放在一个库里", "すべてをひとつのライブラリに"),
             ("Paste or import a plasmid sequence to get its map. Primers keep their stock concentration, location, supplier and order date. Reagents show where they are and which solutions and protocols use them.",
              "粘贴或导入质粒序列就有质粒图；引物记着储存浓度、位置、厂商和订购日期；试剂显示放在哪，以及用它配的溶液和方案。",
              "プラスミド配列を貼るか読み込むとマップに。プライマーは保存濃度・場所・メーカー・注文日、試薬は保管場所と使う溶液・プロトコルを表示。"),
             ("shot", "d-db-libraries")),
            (("Freezer, box, slot", "冰箱、盒子、格子", "冷凍庫・箱・マス"),
             ("Set up −80, −20, 4 °C, liquid nitrogen or room temperature, then boxes of 9×9, 10×10, 8×12 or 5×5. Each tube's label carries concentration, date, who made it and a note.",
              "建好 −80、−20、4 °C、液氮或常温，再放 9×9、10×10、8×12 或 5×5 的盒子。每管标签带浓度、日期、谁做的和备注。",
              "−80・−20・4 °C・液体窒素・室温を作り、9×9・10×10・8×12・5×5 の箱を置きます。ラベルには濃度・日付・作成者・メモ。"),
             ("svg", c_box)),
            (("Put it in a box as you make it", "做好就放进盒子", "作ったらそのまま箱へ"),
             ("After you add a plasmid, freeze cells or add a reagent, Pasero asks where it goes. You can skip it and do it later.",
              "新建质粒、冻存细胞或新建试剂后，会问你放进哪个盒子；也可以先跳过。",
              "プラスミド追加・細胞凍結・試薬追加のあと、どの箱に入れるか聞かれます。あとからでも大丈夫。"),
             ("shot", "d-plasmid-library")),
            (("Every thaw counted", "每次取出都记着", "取り出すたびに記録"),
             ("Taking a tube out of −80 or −20 counts a freeze–thaw. A finished tube frees its slot but keeps its history, and tubes left for six months are marked.",
              "从 −80 或 −20 取出会记一次冻融；用完的管子腾出格子但保留记录；放了半年没动的会标出来。",
              "−80・−20 から出すと凍結融解を 1 回記録。使い切ると枠は空きますが履歴は残り、半年動かないチューブには印が付きます。"),
             None),
        ],
        next=("feature-pcr.html", ("2 · Digest and PCR", "2 · 做酶切跑PCR", "2 · 制限酵素と PCR"))),

    "feature-sequencing.html": dict(
        drawn=SEQ.story,
        num=3, title=("Check your sequencing", "做测序", "シーケンスを確かめる"),
        feat=("Sanger alignment", "测序比对", "サンガー比較"),
        lead=("Drop in an .ab1 file and compare it with your plasmid base by base: peaks, differences and identity in one view.",
              "拖进 .ab1 文件，和你的质粒逐个碱基比对：峰图、差异、一致率一屏看完。",
              ".ab1 を入れて、プラスミドと 1 塩基ずつ比較。波形・違い・一致率をひと目で。"),
        chips=[("Computer", "电脑端", "PC"), ("Unlimited Sanger: Pro", "无限 Sanger：Pro", "Sanger 無制限：Pro")],
        gallery=[G("d-plasmid-sanger", "Sanger trace aligned to the plasmid", "测序峰图和质粒比对", "波形とプラスミドの比較"),
                 G("d-plasmid-trace", "Trace view with a difference selected", "峰图里选中一处差异", "違いを選んだ波形"),
                 G("d-plasmid-map", "Plasmid map with the sequenced region", "质粒图和测过的区域", "読んだ領域とプラスミドマップ")],
        sections=[
            (("Drop in the trace", "把测序文件拖进来", "波形ファイルを入れるだけ"),
             ("Open a plasmid and add one or more .ab1 files. Each read is placed on the reference for you.",
              "打开质粒，拖进一个或几个 .ab1 文件，每条读段自动对到参考序列上。",
              "プラスミドを開いて .ab1 を追加。各リードが参照配列に並びます。"),
             ("shot", "d-plasmid-sanger")),
            (("See every difference", "每一处差异都看得到", "違いをすべて確認"),
             ("Mismatches and gaps are marked on the peaks, with the identity for each read.",
              "错配和缺失都标在峰图上，每条读段有一致率。",
              "ミスマッチやギャップを波形上に表示。リードごとの一致率も。"),
             ("shot", "d-plasmid-trace")),
            (("Passed? Save it as a plasmid", "比对通过，存成质粒", "合格ならプラスミドとして保存"),
             ("When a clone checks out, save it as a new plasmid and put the tube in a box. That is how the next experiment starts.",
              "克隆比对通过后，存成一个新质粒并放进盒子，下一轮实验就从这里开始。",
              "クローンが確認できたら新しいプラスミドとして保存し、箱に入れます。次の実験はここから。"),
             ("svg", c_seq)),
        ],
        next=("feature-cells.html", ("4 · Cell experiments", "4 · 做细胞实验", "4 · 細胞実験"))),

    "feature-cells.html": dict(
        drawn=CELL.story,
        num=4, title=("Run cell experiments", "做细胞实验", "細胞実験"),
        feat=("Cell library", "细胞库", "細胞ライブラリ"),
        lead=("Every culture from thaw to freeze, with passage reminders, and transfection mixes worked out by group.",
              "每瓶细胞从复苏到冻存都有记录，到点提醒传代；转染按组算好配料。",
              "融解から凍結まで細胞を記録し、継代を通知。トランスフェクションも群ごとに計算。"),
        chips=[("Computer + phone", "电脑 + 手机", "PC + スマホ"), ("New culture on the phone: Pro (5 free)", "手机新建细胞追踪：Pro（免费 5 个）", "スマホで新規培養：Pro（無料 5 件）")],
        gallery=[G("d-db-culture", "Culture timeline", "细胞培养时间线", "培養のタイムライン"),
                 G("m-cell-track", "Culture tracking on the phone", "手机上的培养追踪", "スマホの培養記録"),
                 G("d-notes-cells", "A cell experiment in a note", "笔记里的细胞实验", "ノートの細胞実験")],
        sections=[
            (("Thaw, passage, freeze", "复苏、传代、冻存", "融解・継代・凍結"),
             ("Each culture has a timeline with passage number, days in culture, confluence and frozen vials, and a reminder when it is time to split.",
              "每瓶细胞一条时间线：代数、培养天数、汇合度和冻存支数，该传代时提醒你。",
              "培養ごとにタイムライン。継代数・培養日数・コンフルエンス・凍結本数、継代の時期には通知。"),
             ("shot", "d-db-culture")),
            (("Volumes from the vessel", "按培养容器算用量", "容器から量を計算"),
             ("Pick from 42 culture vessels and Pasero works out medium, trypsin and transfection volumes from the growth area.",
              "42 种培养容器可选，按生长面积算出培养基、胰酶和转染用量。",
              "42 種類の培養容器から選ぶと、培地・トリプシン・トランスフェクションの量を面積から計算。"),
             ("svg", c_plate)),
            (("Transfection by group", "转染按组配", "群ごとのトランスフェクション"),
             ("13 transfection reagents built in, including Lipofectamine 3000 and 2000, PEI and FuGENE. Pick plasmids from your library and save it as a note linked to the cells and plasmids.",
              "内置 13 种转染试剂，包括 Lipofectamine 3000、2000、PEI、FuGENE；从质粒库选质粒，存成笔记并关联细胞和质粒。",
              "Lipofectamine 3000・2000、PEI、FuGENE など 13 種類を内蔵。ライブラリからプラスミドを選び、細胞とプラスミドにつながるノートとして保存。"),
             ("shot", "d-notes-cells")),
            (("Count on the grid", "计数板格子图", "計算盤のマス目で"),
             ("Tap the squares you counted on the hemocytometer for cells/mL and viability.",
              "在计数板格子图上点你数过的格子，算出细胞浓度和活率。",
              "数えたマスをタップして cells/mL と生存率を計算。"),
             ("svg", TG.i_cells)),
        ],
        next=("feature-figure.html", ("5 · Figures and papers", "5 · 做机制图，写论文", "5 · 模式図と論文"))),

    "feature-data.html": dict(
        num=6, title=("Analyse your data", "收集细胞处理数据", "データを解析"),
        feat=("Data analysis", "数据分析", "データ解析"),
        lead=("Paste a table and get a figure, with the statistics chosen and written out. Figures go straight into the note's results.",
              "贴上表格就出图，统计方法帮你选好、写好；图直接存进笔记的结果里。",
              "表を貼るだけで図に。統計手法も選んで書き出し、図はノートの結果に入ります。"),
        chips=[("Computer", "电脑端", "PC"), ("qPCR, WB, vector export: Pro", "qPCR、WB、矢量导出：Pro", "qPCR・WB・ベクター出力：Pro")],
        gallery=[G("d-analysis-figure", "A figure made from a pasted table", "贴表格做出的图", "表から作った図"),
                 G("d-analysis-oneclick", "One-click figure", "一键出图", "ワンクリックで図"),
                 G("d-notes-resources", "Results kept with the note", "结果和笔记放在一起", "結果をノートと一緒に")],
        sections=[
            (("Paste, then plot", "贴进去就出图", "貼ってすぐ図に"),
             ("Bar, box and dot plots from a pasted table, with the right test, normalisation and ratio correction to choose from.",
              "贴表格出柱状图、箱线图、点图，统计检验、归一化、比值校正都可以选。",
              "表から棒・箱ひげ・ドット図。検定・正規化・比補正も選べます。"),
             ("shot", "d-analysis-figure")),
            (("Make it yours", "样式自己调", "見た目も調整"),
             ("Change colours and line widths, then export. Export without a watermark and as vectors is Pro.",
              "配色、线宽都能调，再导出；无水印和矢量导出是 Pro。",
              "色や線幅を変えて書き出し。透かしなし・ベクター出力は Pro。"),
             ("svg", c_bars)),
            (("Colonies counted in seconds", "菌落几秒数完", "コロニーを数秒で"),
             ("Take a photo of a plate and blue and white colonies are counted separately in under 10 seconds. Tap to fix any it got wrong, then save it to a note.",
              "拍一张平板照片，蓝斑白斑分开数，不到 10 秒；认错的点掉、漏的补上，再存进笔记。",
              "プレートを撮ると青と白を分けて 10 秒以内にカウント。違うものはタップで直してノートに保存。"),
             ("shot", "d-notes-resources")),
        ],
        next=("feature-slides.html", ("7 · Slides, posters, figures", "7 · 做组会ppt", "7 · スライド・ポスター・図"))),

    "feature-slides.html": dict(
        drawn=SLIDE.story,
        num=7, title=("Make lab-meeting slides", "做组会ppt", "ラボミーティングのスライド"),
        feat=("Slides", "幻灯片", "スライド"),
        lead=("Your notes and results laid out as slides. Posters, conference talks and journal clubs with AI, and the figures drawn in the same place.",
              "笔记和结果直接排成幻灯片。海报、学会报告、读论文交给 AI，插图也在这里画。",
              "ノートと結果がそのままスライドに。ポスター・学会発表・論文紹介は AI で、図も同じ場所で描けます。"),
        chips=[("Computer", "电脑端", "PC"), ("Results to PPTX: Pro", "结果转 PPTX：Pro", "結果を PPTX に：Pro")],
        gallery=[G("d-pres-slides", "Slides from saved results", "用结果生成的幻灯片", "結果から作ったスライド"),
                 G("d-pres-meeting", "Lab meeting deck", "组会幻灯片", "ミーティング資料"),
                 G("d-pres-journal", "Journal club slides", "文献汇报幻灯片", "論文紹介のスライド"),
                 G("d-pres-poster", "A poster", "海报", "ポスター")],
        sections=[
            (("From results to slides", "从结果到幻灯片", "結果からスライドへ"),
             ("Figures and counts you saved in notes are all there to pick. Choose them and the deck is laid out.",
              "笔记里存过的图和计数结果都能选，选好就排成一套幻灯片。",
              "ノートに保存した図やカウントを選ぶだけでスライドに。"),
             ("shot", "d-pres-slides")),
            (("Journal club and posters", "文献汇报和海报", "論文紹介とポスター"),
             ("Pasero AI can draft journal-club slides, conference slides and posters. It runs on credits and is not offered in mainland China yet.",
              "Pasero AI 可以起草文献汇报、学会 PPT 和海报；按点数使用，中国大陆暂不提供。",
              "Pasero AI が論文紹介・学会スライド・ポスターを下書き。ポイント制で、中国本土では未提供。"),
             ("shot", "d-pres-journal")),
            (("Ready for Monday", "周一组会不慌", "月曜のミーティングも安心"),
             ("Export the deck as PPTX and keep editing in PowerPoint or Keynote.",
              "导出成 PPTX，在 PowerPoint 或 Keynote 里接着改。",
              "PPTX に書き出して PowerPoint や Keynote で続きを。"),
             ("svg", c_slide)),
        ],
        next=("feature-tracking.html", ("Back to step 1", "回到第 1 步", "ステップ 1 へ"))),

    "feature-figure.html": dict(
        num=5, title=("Draw figures, write the paper", "做机制图，写论文", "模式図と論文"),
        feat=("Figure canvas", "作图画布", "作図キャンバス"),
        lead=("Plasmid maps, gene maps and icons on one canvas, ready for a slide, a poster or a paper.",
              "质粒图、基因图和图标拼在一张画布上，放进幻灯片、海报或论文。",
              "プラスミド図・遺伝子図・アイコンを 1 枚のキャンバスに。スライド・ポスター・論文へ。"),
        chips=[("Computer", "电脑端", "PC"), ("Free: 3 canvases, with watermark", "免费存 3 张，导出带水印", "無料：3 枚まで、透かしあり")],
        gallery=[G("d-figure-canvas", "Figure canvas", "作图画布", "作図キャンバス"),
                 G("d-pres-poster", "A poster from the canvas", "画布做的海报", "キャンバスで作ったポスター"),
                 G("d-plasmid-map", "A plasmid map to drop in", "可以放进去的质粒图", "配置できるプラスミド図")],
        sections=[
            (("2,000+ icons", "两千多个图标", "2,000 個以上のアイコン"),
             ("117 icons of our own plus 2,125 from Bioicons, with sample figures to start from.",
              "自有图标 117 个，加上 Bioicons 的 2,125 个，还有样图可以照着改。",
              "オリジナル 117 個と Bioicons の 2,125 個。見本の図から始められます。"),
             ("shot", "d-figure-canvas")),
            (("Flowcharts from your notes", "从笔记生成流程图", "ノートからフローチャート"),
             ("Turn the steps in a note into a flowchart, then tidy it on the canvas.",
              "把笔记里的步骤生成流程图，再在画布上调整。",
              "ノートの手順をフローチャートにして、キャンバスで整えます。"),
             ("svg", c_plasmid)),
            (("Into slides and posters", "放进幻灯片和海报", "スライドやポスターへ"),
             ("Insert a figure into your slides or a poster. Unlimited canvases and export without a watermark are Pro.",
              "图可以插进幻灯片或海报；不限张数和无水印导出是 Pro。",
              "図をスライドやポスターに挿入。枚数無制限・透かしなし出力は Pro。"),
             ("shot", "d-pres-poster")),
        ],
        next=("feature-data.html", ("6 · Analyse your data", "6 · 收集细胞处理数据", "6 · データを解析"))),

    "feature-tracking.html": dict(
        num=None, title=("Back to step 1", "回到第 1 步", "ステップ 1 へ戻る"),
        feat=("Material tracking", "材料追踪", "材料の追跡"),
        lead=("Open one tube and see every experiment it went through. What you make becomes the material for the next round.",
              "点开一管材料，看它做过哪些实验；这一轮做出来的东西，就是下一轮的材料。",
              "1 本のチューブから、使われた実験をすべて表示。作ったものが次の材料に。"),
        chips=[("Computer", "电脑端", "PC"), ("Material tracking: Pro", "材料追踪：Pro", "材料の追跡：Pro")],
        gallery=[G("d-hero-loop", "The research loop", "研究闭环", "研究のサイクル"),
                 G("d-db-libraries", "A reagent and the notes that used it", "一个试剂和用过它的笔记", "試薬と使ったノート"),
                 G("d-notes-resources", "Linked materials in a note", "笔记里关联的材料", "ノートにつながる材料")],
        sections=[
            (("Where has this tube been?", "这管东西用在哪了", "このチューブの行き先"),
             ("From a plasmid, reagent or cell line, jump to every note that used it.",
              "从一个质粒、试剂或细胞，跳到所有用过它的笔记。",
              "プラスミド・試薬・細胞から、使ったノートすべてへ。"),
             ("shot", "d-db-libraries")),
            (("Notes point back to the box", "笔记里点一下回到格子", "ノートから箱へ"),
             ("Linked materials in a note show their box and slot, like BOX-001 · A1. Tap it to go there.",
              "笔记里的关联材料后面显示盒子和格子，比如 BOX-001 · A1，点一下就跳过去。",
              "ノートの材料には箱とマス（例：BOX-001 · A1）。タップで移動。"),
             ("shot", "d-notes-resources")),
            (("The loop closes", "一个圈闭合了", "サイクルがつながる"),
             ("A sequenced clone saved as a plasmid goes back into a box and becomes step 1 of the next experiment.",
              "测序通过存成质粒，放回盒子，就是下一轮实验的第 1 步。",
              "シーケンス済みのクローンをプラスミドとして箱に戻せば、次の実験のステップ 1 に。"),
             ("svg", c_box)),
        ],
        next=("feature-bench.html", ("Bench mode", "实验台模式", "ベンチモード"))),

    "feature-bench.html": dict(
        num=None, title=("Talk, hands free", "动嘴不动手", "手を使わず、声で"),
        feat=("Bench mode", "实验台模式", "ベンチモード"),
        lead=("Stand your phone on the bench. Start timers, hear the next step and add to your note by voice, with gloves on.",
              "手机立在实验台上，戴着手套也能用声音计时、听下一步、记笔记。",
              "スマホをベンチに立てて、手袋のまま声でタイマー・次の手順・ノート記録。"),
        chips=[("Phone", "手机端", "スマホ"), ("No AI needed", "不用 AI", "AI 不要")],
        gallery=[G("m-notes-todo", "Running timers", "进行中的计时", "動いているタイマー"),
                 G("m-notes-reminder", "Lock-screen reminder", "锁屏提醒", "ロック画面の通知"),
                 G("m-home", "Phone home", "手机首页", "スマホのホーム")],
        sections=[
            (("Timers by voice", "说一句就计时", "声でタイマー"),
             ("Presets like 42 s heat shock or 30 min incubation, with a lock-screen reminder when they end.",
              "常用计时一句话启动，比如热激 42 秒、孵育 30 分钟，到点锁屏提醒。",
              "ヒートショック 42 秒や 30 分インキュベーションなどをひと言で。終わるとロック画面に通知。"),
             ("shot", "m-notes-todo")),
            (("Steps read aloud", "步骤念给你听", "手順を読み上げ"),
             ("Ask for the next step and Pasero reads it out, so you don't touch the screen with wet gloves.",
              "说「下一步」，Pasero 把步骤念出来，湿手套不用碰屏幕。",
              "「次」と言えば手順を読み上げ。濡れた手袋で画面に触れずに。"),
             ("svg", c_bench)),
            (("Say it, it's in the note", "说出来就记下", "話せばノートに"),
             ("Anything you say is added to the note. Search also works by voice, all without AI.",
              "说的话直接记进笔记；搜索也能用说的，全程不用 AI。",
              "話した内容はノートへ。検索も声で。AI は使いません。"),
             ("shot", "m-notes-reminder")),
        ],
        next=("feature-materials.html", ("1 · Find materials", "1 · 找材料做实验", "1 · 材料を探す"))),
}

if __name__ == "__main__":
    for fname, p in PAGES.items():
        open(SG.SITE + fname, "w").write(build(p))
    print(len(PAGES), "pages")
