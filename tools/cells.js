/* Cell counting (hemocytometer) and seeding calculator */
(function () {
  'use strict';
  var P = window.PTools, T = P.T, $ = function (id) { return document.getElementById(id); };
  var PLATES = [
    ['96', { en: '96-well plate', zh: '96 孔板', ja: '96 ウェルプレート' }, 96, 100, 'µL'],
    ['48', { en: '48-well plate', zh: '48 孔板', ja: '48 ウェルプレート' }, 48, 300, 'µL'],
    ['24', { en: '24-well plate', zh: '24 孔板', ja: '24 ウェルプレート' }, 24, 500, 'µL'],
    ['12', { en: '12-well plate', zh: '12 孔板', ja: '12 ウェルプレート' }, 12, 1, 'mL'],
    ['6', { en: '6-well plate', zh: '6 孔板', ja: '6 ウェルプレート' }, 6, 2, 'mL'],
    ['d35', { en: '35 mm dish', zh: '35 mm 皿', ja: '35 mm ディッシュ' }, 1, 2, 'mL'],
    ['d60', { en: '60 mm dish', zh: '60 mm 皿', ja: '60 mm ディッシュ' }, 1, 4, 'mL'],
    ['d100', { en: '100 mm dish', zh: '100 mm 皿', ja: '100 mm ディッシュ' }, 1, 10, 'mL'],
    ['t25', { en: 'T25 flask', zh: 'T25 培养瓶', ja: 'T25 フラスコ' }, 1, 5, 'mL'],
    ['t75', { en: 'T75 flask', zh: 'T75 培养瓶', ja: 'T75 フラスコ' }, 1, 12, 'mL'],
    ['custom', { en: 'Other', zh: '其他', ja: 'その他' }, null, null, null]
  ];
  /* Every chamber's ruling is built on 1 mm²; what changes is the depth and which squares you count.
     vol = µL in one counted square. Hint says which squares people usually count. */
  var CHAMBERS = [
    ['neubauer', { en: 'Improved Neubauer (1 mm²)', zh: 'Improved Neubauer（1 mm² 大格）', ja: '改良ノイバウエル（1 mm²）' }, 0.1,
      { en: 'Depth 0.1 mm, so one large square holds 0.1 µL. Usually the 4 corner squares.', zh: '深 0.1 mm，一个大格 0.1 µL。通常数四个角的大格。', ja: '深さ 0.1 mm、大区画 1 つで 0.1 µL。通常は四隅の 4 区画。' }],
    ['burker', { en: 'Bürker-Türk / Bürker (1 mm²)', zh: 'Bürker-Türk / Bürker（1 mm² 大格）', ja: 'ビュルケル・チュルク（1 mm²）' }, 0.1,
      { en: 'Depth 0.1 mm, so one large square holds 0.1 µL.', zh: '深 0.1 mm，一个大格 0.1 µL。', ja: '深さ 0.1 mm、大区画 1 つで 0.1 µL。' }],
    ['fuchs', { en: 'Fuchs-Rosenthal (0.2 mm deep)', zh: 'Fuchs-Rosenthal（深 0.2 mm）', ja: 'フックス・ローゼンタール（深さ 0.2 mm）' }, 0.2,
      { en: 'One square holds 0.2 µL. Counting 4 squares (often along the diagonal) and adding them up, the sum × 1.25 is cells per µL.',
        zh: '一格 0.2 µL。数 4 格（常数对角线上的 4 格）加起来，总数 × 1.25 就是每 µL 的细胞数。',
        ja: '1 区画 0.2 µL。4 区画（対角線上が多い）を数えて合計すると、合計 × 1.25 が 1 µL あたりの細胞数。' }],
    ['small', { en: 'Centre 0.2 mm squares', zh: '中央 0.2 mm 中格', ja: '中央 0.2 mm 区画' }, 0.004,
      { en: 'Neubauer or Thoma centre squares: 0.2 × 0.2 mm × 0.1 mm = 0.004 µL per square. For small or dense cells (yeast, bacteria, red blood cells); usually 5 squares.',
        zh: 'Neubauer 或 Thoma 中央的中格：0.2 × 0.2 mm × 0.1 mm，每格 0.004 µL。用于很小或很密的细胞（酵母、细菌、红细胞），通常数 5 格。',
        ja: 'ノイバウエル／トーマ中央の区画：0.2 × 0.2 mm × 0.1 mm、1 区画 0.004 µL。小さい・密な細胞（酵母、細菌、赤血球）向け、通常 5 区画。' }],
    ['custom', { en: 'Other (enter volume)', zh: '其他（自己填体积）', ja: 'その他（容積を入力）' }, null,
      { en: 'Check the volume printed on your chamber or its manual.', zh: '体积看计数板上的标注或说明书。', ja: '計算盤の刻印や説明書で容積を確認してください。' }]
  ];
  var chamber = $('chamber');
  function chamberRow() { return CHAMBERS.filter(function (c) { return c[0] === chamber.value; })[0] || CHAMBERS[0]; }
  function fillChambers() {
    var v = chamber.value;
    if (!v) { try { v = localStorage.getItem('pasero.cells.chamber') || ''; } catch (e) { v = ''; } }
    chamber.innerHTML = CHAMBERS.map(function (c) { return '<option value="' + c[0] + '">' + P.esc(T(c[1])) + '</option>'; }).join('');
    chamber.value = CHAMBERS.some(function (c) { return c[0] === v; }) ? v : 'neubauer';
    showChamber();
  }
  function showChamber() {
    var c = chamberRow();
    $('chamberHint').textContent = T(c[3]);
    $('customBox').hidden = c[0] !== 'custom';
    drawGrid();
    if (typeof showEntry === 'function' && entry) showEntry();
  }
  chamber.addEventListener('change', function () {
    try { localStorage.setItem('pasero.cells.chamber', chamber.value); } catch (e) { /* private mode */ }
    showChamber(); render();
  });
  function squareVolume() { var c = chamberRow(); return c[2] != null ? c[2] : P.val('sqVol'); } /* µL */

  /* ---- the counting grid: what each chamber looks like under the microscope, and which squares were counted.
     cells = squares you can pick (n × n), sub = finer lines drawn inside each, pick = the usual choice. */
  var GRIDS = {
    neubauer: { n: 3, sub: function (r, c) { return r === 1 && c === 1 ? 5 : 4; }, pick: [[0, 0], [0, 2], [2, 0], [2, 2]] },
    burker: { n: 3, sub: function () { return 4; }, pick: [[0, 0], [0, 2], [2, 0], [2, 2]] },
    fuchs: { n: 4, sub: function () { return 4; }, pick: [[0, 0], [1, 1], [2, 2], [3, 3]] },
    small: { n: 5, sub: function () { return 4; }, pick: [[0, 0], [0, 4], [2, 2], [4, 0], [4, 4]] }
  };
  var picked = {};
  function pickKey(id) { return 'pasero.cells.grid.' + id; }
  function loadPick(id) {
    if (picked[id]) return picked[id];
    var v = null; try { v = JSON.parse(localStorage.getItem(pickKey(id)) || 'null'); } catch (e) { v = null; }
    picked[id] = Array.isArray(v) && v.length ? v : GRIDS[id].pick.map(function (p) { return p[0] + ',' + p[1]; });
    return picked[id];
  }
  function gridSquares() { var g = GRIDS[chamberRow()[0]]; return g ? loadPick(chamberRow()[0]).length : null; }
  function drawGrid() {
    var id = chamberRow()[0], g = GRIDS[id], box = $('gridBox');
    box.hidden = !g;
    if (!g) return;
    var on = loadPick(id), W = 300, pad = 6, size = (W - 2 * pad) / g.n, out = [];
    for (var r = 0; r < g.n; r++) for (var c = 0; c < g.n; c++) {
      var x = pad + c * size, y = pad + r * size, k = r + ',' + c, sel = on.indexOf(k) >= 0, sub = g.sub(r, c);
      out.push('<g data-k="' + k + '" role="button" tabindex="0" aria-pressed="' + sel + '" style="cursor:pointer">' +
        '<rect x="' + x + '" y="' + y + '" width="' + size + '" height="' + size + '" fill="' + (sel ? '#d9efe5' : '#ffffff') + '" stroke="none"/>');
      for (var i = 1; i < sub; i++) {
        var d = size * i / sub;
        out.push('<line x1="' + (x + d) + '" y1="' + y + '" x2="' + (x + d) + '" y2="' + (y + size) + '" stroke="#c9d6cf" stroke-width="0.7"/>' +
                 '<line x1="' + x + '" y1="' + (y + d) + '" x2="' + (x + size) + '" y2="' + (y + d) + '" stroke="#c9d6cf" stroke-width="0.7"/>');
      }
      if (sel) out.push('<rect x="' + (x + 2) + '" y="' + (y + 2) + '" width="' + (size - 4) + '" height="' + (size - 4) + '" fill="none" stroke="#16876c" stroke-width="3" rx="2"/>' +
        '<text x="' + (x + size / 2) + '" y="' + (y + size / 2 + 7) + '" text-anchor="middle" font-size="' + Math.min(22, size / 3) + '" font-weight="700" fill="#16876c">' + (on.indexOf(k) + 1) + '</text>');
      out.push('</g>');
    }
    for (var l = 0; l <= g.n; l++) {  /* the bold lines that mark the squares you count */
      var p = pad + l * size;
      out.push('<line x1="' + p + '" y1="' + pad + '" x2="' + p + '" y2="' + (W - pad) + '" stroke="#5b6b62" stroke-width="2"/>' +
               '<line x1="' + pad + '" y1="' + p + '" x2="' + (W - pad) + '" y2="' + p + '" stroke="#5b6b62" stroke-width="2"/>');
    }
    $('grid').innerHTML = out.join('');
    var vol = chamberRow()[2];
    $('gridNote').textContent = T(on.length + ' squares × ' + P.fmt(vol, 4) + ' µL = ' + P.fmt(on.length * vol, 4) + ' µL counted',
      '已选 ' + on.length + ' 格 × ' + P.fmt(vol, 4) + ' µL = 共数了 ' + P.fmt(on.length * vol, 4) + ' µL',
      on.length + ' 区画 × ' + P.fmt(vol, 4) + ' µL = 計 ' + P.fmt(on.length * vol, 4) + ' µL');
  }
  function toggle(k) {
    var id = chamberRow()[0], on = loadPick(id).slice(), i = on.indexOf(k);
    if (i >= 0) { if (on.length > 1) on.splice(i, 1); } else on.push(k);
    picked[id] = on;
    try { localStorage.setItem(pickKey(id), JSON.stringify(on)); } catch (e) { /* private mode */ }
    drawGrid(); render();
  }
  $('grid').addEventListener('click', function (ev) { var g = ev.target.closest('g[data-k]'); if (g) toggle(g.getAttribute('data-k')); });
  $('grid').addEventListener('keydown', function (ev) {
    if (ev.key !== 'Enter' && ev.key !== ' ') return;
    var g = ev.target.closest('g[data-k]'); if (g) { ev.preventDefault(); toggle(g.getAttribute('data-k')); }
  });

  var plate = $('plate');
  function fillPlates() {
    var v = plate.value || '24';
    plate.innerHTML = PLATES.map(function (p) { return '<option value="' + p[0] + '">' + P.esc(T(p[1])) + '</option>'; }).join('');
    plate.value = v;
  }
  plate.addEventListener('change', function () {
    var p = PLATES.filter(function (x) { return x[0] === plate.value; })[0];
    if (p && p[2]) { $('wells').value = p[2]; $('vpw').value = p[3]; $('vpwU').value = p[4]; }
  });
  var mode = P.seg('mode', function (v) { $('hemoBox').hidden = v !== 'hemo'; $('directBox').hidden = v === 'hemo'; render(); });

  function counts(id) {
    return String($(id).value || '').split(/[\s,;，、]+/).map(P.num).filter(function (x) { return isFinite(x) && x >= 0; });
  }
  function cellsText(x) { return P.fmt(x, 3); }
  function sum(a) { return a.reduce(function (x, y) { return x + y; }, 0); }

  /* Choices a lab makes once (how they write the count, whether they dilute) are remembered. */
  function remember(name, v) { try { localStorage.setItem('pasero.cells.' + name, v); } catch (e) { /* private mode */ } }
  function restoreSeg(name) {
    var v; try { v = localStorage.getItem('pasero.cells.' + name); } catch (e) { v = null; }
    var box = document.querySelector('[data-seg="' + name + '"]'); if (!v || !box) return;
    var b = box.querySelector('button[data-v="' + v + '"]'); if (!b) return;
    box.querySelectorAll('button[data-v]').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
  }
  restoreSeg('entry'); restoreSeg('dil');
  var entry = P.seg('entry', function (v) { remember('entry', v); showEntry(); render(); });
  var dil = P.seg('dil', function (v) { remember('dil', v); $('dfBox').hidden = v !== 'other'; render(); });
  function showEntry() {
    var total = entry() !== 'each';
    $('squaresBox').hidden = !total || gridSquares() !== null;
    $('liveHint').textContent = total
      ? T('The number on the tally counter after counting all the squares.', '数完所有格子后计数器上的数字。', '全区画を数え終えたときのカウンターの数字。')
      : T('One number per square, separated by spaces or commas.', '每格一个数，用空格或逗号隔开。', '1 区画につき 1 つ、スペースかカンマで区切って入力。');
    if (total) {  /* switching from per-square lists: keep the totals */
      ['live', 'dead'].forEach(function (id) { var c = counts(id); if (c.length > 1) $(id).value = P.plain ? P.plain(sum(c)) : String(sum(c)); });
    }
  }
  $('dfBox').hidden = dil() !== 'other';
  function dilution() { var v = dil(); return v === 'other' ? P.val('df') : Number(v || 1); }

  function count() {
    var out = $('countOut');
    if (mode() === 'direct') {
      var d = P.val('direct');
      out.innerHTML = '';
      return d > 0 ? { perMl: d } : null;
    }
    var each = entry() === 'each';
    var live = counts('live'), dead = counts('dead'), df = dilution(), sq = squareVolume();
    var n = each ? live.length : (gridSquares() !== null ? gridSquares() : Math.round(P.val('squares')));
    var mismatch = each && gridSquares() !== null && live.length !== gridSquares();
    if (!live.length || !(n >= 1) || !(df > 0) || !(sq > 0)) {
      out.innerHTML = '<p class="tl-note">' + P.esc(T('Enter the live count, how many squares, and the chamber.', '请填写活细胞数、数了几格，并选好计数板。', '生細胞数、区画数、計算盤を入力してください。')) + '</p>';
      return null;
    }
    var sLive = sum(live), sDead = dead.length ? sum(dead) : null;
    var counted = n * sq;                  /* µL of sample actually looked at */
    var perUl = sLive * df / counted, perMl = perUl * 1e3;
    var how = P.fmt(sLive, 6) + ' ÷ (' + n + ' × ' + P.fmt(sq, 4) + ' µL)' + (df !== 1 ? ' × ' + P.fmt(df, 3) : '');
    var html = '<div class="tl-big" style="margin-top:6px"><span class="k">' + P.esc(T('Live cells', '活细胞', '生細胞')) + '</span><span class="v">' + cellsText(perMl) +
      '<small>' + P.esc(T('cells/mL', '个/mL', '個/mL')) + '</small></span><span class="s">' +
      P.esc(T('= ' + cellsText(perUl) + ' cells/µL · ' + how, '= ' + cellsText(perUl) + ' 个/µL · ' + how, '= ' + cellsText(perUl) + ' 個/µL · ' + how)) + '</span></div>';
    var warn = '';
    if (sDead !== null) {
      var via = sLive / (sLive + sDead) * 100;
      html += '<dl class="tl-kv"><dt>' + T('Viability', '活率', '生存率') + '</dt><dd>' + P.fixed(via, 1) + ' %</dd>' +
        '<dt>' + T('Total cells', '总细胞', '総細胞数') + '</dt><dd>' + cellsText((sLive + sDead) * df / counted * 1e3) + ' ' + P.esc(T('cells/mL', '个/mL', '個/mL')) + '</dd></dl>';
      if (via < 80) warn = T('Viability below 80%. Check the culture before seeding an experiment.', '活率低于 80%，铺板做实验前先检查一下细胞状态。', '生存率が 80% 未満です。実験に使う前に細胞の状態を確認してください。');
    }
    if (sLive < 100) warn = (warn ? warn + ' ' : '') + T('Fewer than 100 cells counted in all; count more squares for a steadier number.',
      '一共数到的不到 100 个，多数几格结果会更稳。', '合計 100 個未満です。区画を増やすと安定します。');
    if (sq === 0.1 && (sLive / n > 200)) warn = (warn ? warn + ' ' : '') + T('More than 200 cells per square is hard to count; dilute and count again.',
      '每格超过 200 个很难数准，建议稀释后再数。', '1 区画 200 個を超えると数えにくいので、希釈して数え直してください。');
    if (mismatch) warn = (warn ? warn + ' ' : '') + T('You entered ' + live.length + ' numbers but marked ' + gridSquares() + ' squares on the grid; the numbers you entered are used.',
      '填了 ' + live.length + ' 个数，图上选了 ' + gridSquares() + ' 格；按填的数计算。', live.length + ' 個の値に対し図では ' + gridSquares() + ' 区画を選択しています。入力した値で計算します。');
    out.innerHTML = html + '<p class="tl-warn">' + P.esc(warn) + '</p>';
    return { perMl: perMl };
  }

  function need(c) {
    var out = $('needOut'), want = P.val('need');
    if (!c || !(want > 0)) { out.innerHTML = ''; return; }
    var ul = want / (c.perMl / 1e3);
    out.innerHTML = '<div class="tl-big"><span class="k">' + P.esc(T('Take', '取', '取る量')) + '</span><span class="v">' + P.fmt(ul, 4) + '<small>µL</small></span><span class="s">' +
      P.esc(T(cellsText(want) + ' cells ÷ ' + cellsText(c.perMl / 1e3) + ' cells/µL', cellsText(want) + ' 个 ÷ ' + cellsText(c.perMl / 1e3) + ' 个/µL', cellsText(want) + ' 個 ÷ ' + cellsText(c.perMl / 1e3) + ' 個/µL')) +
      '</span></div>' + (ul < 2 ? '<p class="tl-warn">' + P.esc(T('Less than 2 µL is hard to pipette accurately; dilute the cells first.', '不到 2 µL 很难移准，建议先稀释细胞。', '2 µL 未満は正確に量りにくいので、先に希釈してください。')) + '</p>' : '');
  }

  function render() {
    var c = count(), out = $('seedOut');
    need(c);
    var wells = Math.round(P.val('wells')), cpw = P.val('cpw'), vpw = P.val('vpw') * ($('vpwU').value === 'mL' ? 1e-3 : 1e-6), extra = P.val('extra');
    if (!(extra >= 0)) extra = 0;
    if (!c) { out.innerHTML = '<p class="tl-note">' + P.esc(T('Count the cells first.', '请先完成细胞计数。', 'まず細胞を数えてください。')) + '</p>'; return; }
    if (!(wells >= 1 && cpw > 0 && vpw > 0)) { out.innerHTML = '<p class="tl-note">' + P.esc(T('Enter wells, cells per well and medium per well.', '请填写孔数、每孔细胞数和每孔培养基体积。', 'ウェル数、1 ウェルあたりの細胞数と培地量を入力してください。')) + '</p>'; return; }
    var n = wells * (1 + extra / 100);
    var cells = n * cpw, totalL = n * vpw, suspL = cells / c.perMl / 1e3; /* perMl -> per L: ×1e3 */
    var mediumL = totalL - suspL;
    var density = cpw / (vpw * 1e3); /* cells per mL in the mix */
    var vol = function (l) { if (!(l > 0)) return '0 µL'; var b = P.bestVol(l); return P.fmt(b.v, 4) + ' ' + b.u; };
    var html = '<div class="tl-big"><span class="k">' + P.esc(T('Cell suspension', '细胞悬液', '細胞懸濁液')) + '</span><span class="v">' + vol(suspL).replace(' ', '<small>') + '</small></span>' +
      '<span class="s">' + (mediumL < 0 ? P.esc(T('More than the total volume — see below.', '超过了总体积，见下方提示。', '全量を超えています（下の注意を参照）。')) : P.esc(T('+ ' + vol(Math.max(mediumL, 0)) + ' medium = ' + vol(totalL), '+ ' + vol(Math.max(mediumL, 0)) + ' 培养基 = ' + vol(totalL), '+ 培地 ' + vol(Math.max(mediumL, 0)) + ' = ' + vol(totalL)))) + '</span></div>';
    var steps = mediumL < 0 ? [] : [
      T('Mix ' + vol(suspL) + ' of cell suspension with ' + vol(Math.max(mediumL, 0)) + ' of medium (' + P.fmt(n, 4) + ' wells’ worth, ' + P.fmt(extra, 3) + '% extra).',
        '取 ' + vol(suspL) + ' 细胞悬液，加 ' + vol(Math.max(mediumL, 0)) + ' 培养基混匀（按 ' + P.fmt(n, 4) + ' 孔配制，含 ' + P.fmt(extra, 3) + '% 余量）。',
        '細胞懸濁液 ' + vol(suspL) + ' と培地 ' + vol(Math.max(mediumL, 0)) + ' を混ぜます（' + P.fmt(n, 4) + ' ウェル分、余裕分 ' + P.fmt(extra, 3) + '%）。'),
      T('The mix is ' + cellsText(density) + ' cells/mL.', '混合后细胞浓度为 ' + cellsText(density) + ' 个/mL。', '混合後の細胞濃度は ' + cellsText(density) + ' 個/mL です。'),
      T('Add ' + vol(vpw) + ' to each of ' + wells + ' wells (' + cellsText(cpw) + ' cells each).', '每孔加 ' + vol(vpw) + '，共 ' + wells + ' 孔（每孔 ' + cellsText(cpw) + ' 个细胞）。', '各ウェルに ' + vol(vpw) + ' ずつ、' + wells + ' ウェルに加えます（1 ウェル ' + cellsText(cpw) + ' 個）。')
    ];
    var warn = '';
    if (mediumL < 0) warn = T('The cells are too dilute for this volume. Spin them down and resuspend at ' + cellsText(density) + ' cells/mL or higher.',
      '细胞太稀，装不下这个体积。离心后用更少的培养基重悬，浓度至少 ' + cellsText(density) + ' 个/mL。',
      '細胞が薄すぎてこの量に収まりません。遠心して、' + cellsText(density) + ' 個/mL 以上で再懸濁してください。');
    else if (suspL < 2e-6) warn = T('Less than 2 µL of suspension is hard to pipette accurately; dilute the cells first.', '细胞悬液不到 2 µL，很难移准，建议先稀释。', '細胞懸濁液が 2 µL 未満で正確に量りにくいので、先に希釈してください。');
    html += '<ol class="tl-steps">' + steps.map(function (s) { return '<li>' + P.esc(s) + '</li>'; }).join('') + '</ol><p class="tl-warn">' + P.esc(warn) + '</p>' +
      '<p class="tl-note" style="margin-top:10px">' + P.esc(T('Mix the tube gently between wells so the cells don’t settle.', '分装时轻轻混匀，避免细胞沉底。', 'ウェルごとに軽く混ぜて、細胞が沈まないようにします。')) + '</p>';
    out.innerHTML = html;
  }
  fillPlates();
  fillChambers();
  showEntry();
  P.onLang(function () { fillPlates(); fillChambers(); showEntry(); });
  P.live('main', render);
})();
