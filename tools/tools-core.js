/* Pasero free lab tools: shared helpers.
   Everything here runs in the visitor's browser. Nothing is sent anywhere:
   the pages also carry a Content-Security-Policy with connect-src 'none'. */
(function () {
  'use strict';

  function lang() {
    try { return (window.PaseroI18n && window.PaseroI18n.getLanguage()) || 'en'; } catch (e) { return 'en'; }
  }
  /* T({en, zh, ja}) or T('en', 'zh', 'ja') */
  function T(en, zh, ja) {
    var o = typeof en === 'object' ? en : { en: en, zh: zh, ja: ja };
    var l = lang();
    return (o[l] !== undefined && o[l] !== null) ? o[l] : o.en;
  }
  var listeners = [];
  function onLang(fn) { listeners.push(fn); }
  document.addEventListener('pasero:language', function () {
    setTitle();
    listeners.forEach(function (fn) { try { fn(lang()); } catch (e) { console.error(e); } });
  });
  function setTitle() {
    var b = document.body; if (!b) return;
    var t = b.getAttribute('data-title-' + lang()) || b.getAttribute('data-title-en');
    if (t && document.title !== t) document.title = t;
  }

  /* Numbers ---------------------------------------------------------- */
  function num(v) {
    if (v === null || v === undefined) return NaN;
    var s = String(v).trim().replace(/\s+/g, '').replace(/[×x]10\^?/i, 'e').replace(/,/g, s2dot(String(v)));
    if (s === '') return NaN;
    var n = Number(s);
    return isFinite(n) ? n : NaN;
  }
  /* "1,5" -> decimal comma; "1,000" stays thousands */
  function s2dot(raw) {
    var s = raw.trim();
    if (/^-?\d+,\d{1,2}$/.test(s) || /^-?\d+,\d{4,}$/.test(s)) return '.';
    return '';
  }
  function val(id) { var el = document.getElementById(id); return el ? num(el.value) : NaN; }
  function fmt(x, sig) {
    if (x === null || x === undefined || !isFinite(x)) return '—';
    sig = sig || 4;
    if (x === 0) return '0';
    var a = Math.abs(x);
    if (a >= 1e6 || a < 1e-3) {
      var e = x.toExponential(sig - 1).replace(/\.?0+e/, 'e');
      var parts = e.split('e');
      return parts[0] + ' × 10' + sup(parseInt(parts[1], 10));
    }
    var s = Number(x.toPrecision(sig)).toString();
    if (Math.abs(Number(s)) >= 1000) return Number(s).toLocaleString('en-US', { maximumFractionDigits: 3 });
    return s;
  }
  /* plain number for an input field */
  function plain(x) { return isFinite(x) ? String(Number(x.toPrecision(6))) : ''; }
  function fixed(x, d) { return isFinite(x) ? Number(x.toFixed(d)).toString() : '—'; }
  function sup(n) {
    var m = { '-': '⁻', '0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴', '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹' };
    return String(n).split('').map(function (c) { return m[c] || c; }).join('');
  }

  /* Units (factor to the base unit) ---------------------------------- */
  var U = {
    mass: { g: 1, mg: 1e-3, 'µg': 1e-6, ng: 1e-9, pg: 1e-12 },
    vol: { L: 1, mL: 1e-3, 'µL': 1e-6, nL: 1e-9 },
    molar: { M: 1, mM: 1e-3, 'µM': 1e-6, nM: 1e-9, pM: 1e-12 }
  };
  /* Pick a readable unit for a base-unit value */
  function best(value, table, order) {
    if (!isFinite(value)) return { v: NaN, u: order[0] };
    var a = Math.abs(value);
    for (var i = 0; i < order.length; i++) {
      var f = table[order[i]];
      if (a >= f * 0.9999 || i === order.length - 1) return { v: value / f, u: order[i] };
    }
  }
  function bestMass(g) { return best(g, U.mass, ['g', 'mg', 'µg', 'ng', 'pg']); }
  function bestVol(l) { return best(l, U.vol, ['L', 'mL', 'µL', 'nL']); }
  function bestMolar(m) { return best(m, U.molar, ['M', 'mM', 'µM', 'nM', 'pM']); }

  /* Clipboard (local only) ------------------------------------------- */
  function copy(text, btn) {
    function done() {
      offer('copy');
      if (!btn) return;
      var old = btn.getAttribute('data-label') || btn.textContent;
      btn.setAttribute('data-label', old);
      btn.textContent = T('Copied', '已复制', 'コピーしました');
      setTimeout(function () { btn.textContent = old; }, 1400);
    }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done, function () { fallback(); });
    } else fallback();
    function fallback() {
      var ta = document.createElement('textarea');
      ta.value = text; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0';
      document.body.appendChild(ta); ta.select();
      try { document.execCommand('copy'); done(); } catch (e) {}
      document.body.removeChild(ta);
    }
  }

  /* Save a Blob as a file (stays on the device) */
  function save(blob, name) {
    var url = URL.createObjectURL(blob);
    var a = document.createElement('a');
    a.href = url; a.download = name; document.body.appendChild(a); a.click();
    setTimeout(function () { URL.revokeObjectURL(url); a.remove(); }, 1000);
    offer('save');
  }

  /* After an export: a small card that offers Pasero. The file is already saved, nothing is held back.
     Copying shows it once per visit; closing it ends it for this visit (this tab's sessionStorage). */
  var card = null, timer = 0;
  function visit(key, v) {
    try { if (v) sessionStorage.setItem(key, v); return sessionStorage.getItem(key); } catch (e) { return null; }
  }
  function closeOffer(byHand) {
    clearTimeout(timer);
    if (card) { card.remove(); card = null; }
    if (byHand) visit('pasero-offer-closed', '1');
  }
  function offer(kind) {
    if (visit('pasero-offer-closed')) return;
    if (kind === 'copy') { if (visit('pasero-offer-copy')) return; visit('pasero-offer-copy', '1'); }
    closeOffer();
    var title = kind === 'copy' ? T('Copied!', '复制好了！', 'コピーしました！')
      : kind === 'print' ? T('Ready to print!', '方案准备好了！', '印刷の準備ができました！')
      : T('Exported!', '导出好了！', '書き出しました！');
    card = document.createElement('aside');
    card.className = 'tl-offer'; card.setAttribute('role', 'status');
    card.innerHTML = '<span class="tl-offer-sheedy" aria-hidden="true"></span><div><strong>' + title + '</strong><p>' +
      (kind === 'figure' ? T('Want to keep several figures, or drop the watermark? You can in Pasero.', '想保存多张图、去掉水印？<br>在 Pasero 里都可以', '複数の図を保存したい、透かしを消したい。Pasero ならできます。')
        : T('Keep it in Pasero: figures, data and lab notes in one place, so you never dig through folders again.',
        '存进 Pasero，和实验笔记放一起，<br>下次不用翻文件夹',
        'Pasero なら、図もデータも実験ノートもひとつに。もうフォルダを探し回りません。')) +
      '</p><a href="../download.html?src=tool-prompt" target="_blank" rel="noopener">' + T('Download Pasero free', '免费下载 Pasero', 'Pasero を無料でダウンロード') +
      '</a></div><button type="button" aria-label="' + T('Close', '关闭', '閉じる') + '">×</button>';
    card.querySelector('button').onclick = function () { closeOffer(true); };
    card.querySelector('a').onclick = function () { setTimeout(closeOffer, 300); };
    function wait() { clearTimeout(timer); timer = setTimeout(closeOffer, 20000); }
    card.onmouseenter = card.onfocusin = function () { clearTimeout(timer); };
    card.onmouseleave = wait;
    document.body.appendChild(card);
    wait();
  }
  onLang(function () { closeOffer(); });


  /* Pasero mark on everything a tool lets you download: "Made with Pasero · pasero.app" plus a QR code to the site
     (same idea as the figure canvas's export watermark). The QR is inline so it works offline and inside print frames. */
  var MARK = 'Made with Pasero · pasero.app';
  var QR_SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 31 31" shape-rendering="crispEdges"><rect width="31" height="31" fill="#fff"/><path d="M1,1h1v1h-1zM2,1h1v1h-1zM3,1h1v1h-1zM4,1h1v1h-1zM5,1h1v1h-1zM6,1h1v1h-1zM7,1h1v1h-1zM11,1h1v1h-1zM12,1h1v1h-1zM15,1h1v1h-1zM19,1h1v1h-1zM20,1h1v1h-1zM23,1h1v1h-1zM24,1h1v1h-1zM25,1h1v1h-1zM26,1h1v1h-1zM27,1h1v1h-1zM28,1h1v1h-1zM29,1h1v1h-1zM1,2h1v1h-1zM7,2h1v1h-1zM9,2h1v1h-1zM10,2h1v1h-1zM11,2h1v1h-1zM14,2h1v1h-1zM20,2h1v1h-1zM23,2h1v1h-1zM29,2h1v1h-1zM1,3h1v1h-1zM3,3h1v1h-1zM4,3h1v1h-1zM5,3h1v1h-1zM7,3h1v1h-1zM10,3h1v1h-1zM16,3h1v1h-1zM20,3h1v1h-1zM21,3h1v1h-1zM23,3h1v1h-1zM25,3h1v1h-1zM26,3h1v1h-1zM27,3h1v1h-1zM29,3h1v1h-1zM1,4h1v1h-1zM3,4h1v1h-1zM4,4h1v1h-1zM5,4h1v1h-1zM7,4h1v1h-1zM10,4h1v1h-1zM12,4h1v1h-1zM14,4h1v1h-1zM20,4h1v1h-1zM21,4h1v1h-1zM23,4h1v1h-1zM25,4h1v1h-1zM26,4h1v1h-1zM27,4h1v1h-1zM29,4h1v1h-1zM1,5h1v1h-1zM3,5h1v1h-1zM4,5h1v1h-1zM5,5h1v1h-1zM7,5h1v1h-1zM9,5h1v1h-1zM11,5h1v1h-1zM12,5h1v1h-1zM13,5h1v1h-1zM14,5h1v1h-1zM17,5h1v1h-1zM18,5h1v1h-1zM20,5h1v1h-1zM23,5h1v1h-1zM25,5h1v1h-1zM26,5h1v1h-1zM27,5h1v1h-1zM29,5h1v1h-1zM1,6h1v1h-1zM7,6h1v1h-1zM12,6h1v1h-1zM13,6h1v1h-1zM15,6h1v1h-1zM16,6h1v1h-1zM18,6h1v1h-1zM19,6h1v1h-1zM20,6h1v1h-1zM21,6h1v1h-1zM23,6h1v1h-1zM29,6h1v1h-1zM1,7h1v1h-1zM2,7h1v1h-1zM3,7h1v1h-1zM4,7h1v1h-1zM5,7h1v1h-1zM6,7h1v1h-1zM7,7h1v1h-1zM9,7h1v1h-1zM11,7h1v1h-1zM13,7h1v1h-1zM15,7h1v1h-1zM17,7h1v1h-1zM19,7h1v1h-1zM21,7h1v1h-1zM23,7h1v1h-1zM24,7h1v1h-1zM25,7h1v1h-1zM26,7h1v1h-1zM27,7h1v1h-1zM28,7h1v1h-1zM29,7h1v1h-1zM10,8h1v1h-1zM16,8h1v1h-1zM17,8h1v1h-1zM18,8h1v1h-1zM19,8h1v1h-1zM1,9h1v1h-1zM3,9h1v1h-1zM5,9h1v1h-1zM7,9h1v1h-1zM10,9h1v1h-1zM11,9h1v1h-1zM18,9h1v1h-1zM25,9h1v1h-1zM28,9h1v1h-1zM1,10h1v1h-1zM5,10h1v1h-1zM9,10h1v1h-1zM10,10h1v1h-1zM13,10h1v1h-1zM14,10h1v1h-1zM17,10h1v1h-1zM18,10h1v1h-1zM19,10h1v1h-1zM21,10h1v1h-1zM23,10h1v1h-1zM26,10h1v1h-1zM29,10h1v1h-1zM2,11h1v1h-1zM4,11h1v1h-1zM6,11h1v1h-1zM7,11h1v1h-1zM11,11h1v1h-1zM13,11h1v1h-1zM15,11h1v1h-1zM17,11h1v1h-1zM23,11h1v1h-1zM24,11h1v1h-1zM25,11h1v1h-1zM27,11h1v1h-1zM28,11h1v1h-1zM29,11h1v1h-1zM1,12h1v1h-1zM2,12h1v1h-1zM6,12h1v1h-1zM8,12h1v1h-1zM9,12h1v1h-1zM12,12h1v1h-1zM13,12h1v1h-1zM14,12h1v1h-1zM15,12h1v1h-1zM18,12h1v1h-1zM21,12h1v1h-1zM22,12h1v1h-1zM23,12h1v1h-1zM28,12h1v1h-1zM2,13h1v1h-1zM4,13h1v1h-1zM7,13h1v1h-1zM9,13h1v1h-1zM11,13h1v1h-1zM12,13h1v1h-1zM13,13h1v1h-1zM15,13h1v1h-1zM18,13h1v1h-1zM20,13h1v1h-1zM22,13h1v1h-1zM23,13h1v1h-1zM26,13h1v1h-1zM28,13h1v1h-1zM29,13h1v1h-1zM1,14h1v1h-1zM2,14h1v1h-1zM3,14h1v1h-1zM8,14h1v1h-1zM10,14h1v1h-1zM15,14h1v1h-1zM17,14h1v1h-1zM22,14h1v1h-1zM23,14h1v1h-1zM26,14h1v1h-1zM29,14h1v1h-1zM1,15h1v1h-1zM2,15h1v1h-1zM5,15h1v1h-1zM7,15h1v1h-1zM10,15h1v1h-1zM14,15h1v1h-1zM18,15h1v1h-1zM22,15h1v1h-1zM24,15h1v1h-1zM26,15h1v1h-1zM28,15h1v1h-1zM29,15h1v1h-1zM2,16h1v1h-1zM4,16h1v1h-1zM8,16h1v1h-1zM9,16h1v1h-1zM10,16h1v1h-1zM17,16h1v1h-1zM18,16h1v1h-1zM19,16h1v1h-1zM21,16h1v1h-1zM23,16h1v1h-1zM24,16h1v1h-1zM26,16h1v1h-1zM28,16h1v1h-1zM1,17h1v1h-1zM2,17h1v1h-1zM6,17h1v1h-1zM7,17h1v1h-1zM8,17h1v1h-1zM10,17h1v1h-1zM11,17h1v1h-1zM13,17h1v1h-1zM16,17h1v1h-1zM17,17h1v1h-1zM18,17h1v1h-1zM20,17h1v1h-1zM21,17h1v1h-1zM23,17h1v1h-1zM24,17h1v1h-1zM26,17h1v1h-1zM28,17h1v1h-1zM29,17h1v1h-1zM3,18h1v1h-1zM4,18h1v1h-1zM9,18h1v1h-1zM10,18h1v1h-1zM12,18h1v1h-1zM14,18h1v1h-1zM17,18h1v1h-1zM22,18h1v1h-1zM23,18h1v1h-1zM26,18h1v1h-1zM27,18h1v1h-1zM29,18h1v1h-1zM1,19h1v1h-1zM3,19h1v1h-1zM5,19h1v1h-1zM6,19h1v1h-1zM7,19h1v1h-1zM9,19h1v1h-1zM10,19h1v1h-1zM11,19h1v1h-1zM13,19h1v1h-1zM15,19h1v1h-1zM17,19h1v1h-1zM18,19h1v1h-1zM21,19h1v1h-1zM22,19h1v1h-1zM24,19h1v1h-1zM25,19h1v1h-1zM28,19h1v1h-1zM29,19h1v1h-1zM2,20h1v1h-1zM3,20h1v1h-1zM5,20h1v1h-1zM8,20h1v1h-1zM9,20h1v1h-1zM10,20h1v1h-1zM11,20h1v1h-1zM12,20h1v1h-1zM14,20h1v1h-1zM15,20h1v1h-1zM16,20h1v1h-1zM18,20h1v1h-1zM19,20h1v1h-1zM20,20h1v1h-1zM22,20h1v1h-1zM23,20h1v1h-1zM24,20h1v1h-1zM26,20h1v1h-1zM28,20h1v1h-1zM1,21h1v1h-1zM4,21h1v1h-1zM6,21h1v1h-1zM7,21h1v1h-1zM8,21h1v1h-1zM9,21h1v1h-1zM11,21h1v1h-1zM13,21h1v1h-1zM15,21h1v1h-1zM18,21h1v1h-1zM21,21h1v1h-1zM22,21h1v1h-1zM23,21h1v1h-1zM24,21h1v1h-1zM25,21h1v1h-1zM9,22h1v1h-1zM11,22h1v1h-1zM13,22h1v1h-1zM15,22h1v1h-1zM17,22h1v1h-1zM21,22h1v1h-1zM25,22h1v1h-1zM27,22h1v1h-1zM28,22h1v1h-1zM29,22h1v1h-1zM1,23h1v1h-1zM2,23h1v1h-1zM3,23h1v1h-1zM4,23h1v1h-1zM5,23h1v1h-1zM6,23h1v1h-1zM7,23h1v1h-1zM13,23h1v1h-1zM14,23h1v1h-1zM17,23h1v1h-1zM20,23h1v1h-1zM21,23h1v1h-1zM23,23h1v1h-1zM25,23h1v1h-1zM26,23h1v1h-1zM28,23h1v1h-1zM29,23h1v1h-1zM1,24h1v1h-1zM7,24h1v1h-1zM11,24h1v1h-1zM12,24h1v1h-1zM13,24h1v1h-1zM16,24h1v1h-1zM18,24h1v1h-1zM21,24h1v1h-1zM25,24h1v1h-1zM26,24h1v1h-1zM29,24h1v1h-1zM1,25h1v1h-1zM3,25h1v1h-1zM4,25h1v1h-1zM5,25h1v1h-1zM7,25h1v1h-1zM9,25h1v1h-1zM10,25h1v1h-1zM11,25h1v1h-1zM13,25h1v1h-1zM16,25h1v1h-1zM18,25h1v1h-1zM19,25h1v1h-1zM21,25h1v1h-1zM22,25h1v1h-1zM23,25h1v1h-1zM24,25h1v1h-1zM25,25h1v1h-1zM29,25h1v1h-1zM1,26h1v1h-1zM3,26h1v1h-1zM4,26h1v1h-1zM5,26h1v1h-1zM7,26h1v1h-1zM10,26h1v1h-1zM11,26h1v1h-1zM13,26h1v1h-1zM14,26h1v1h-1zM17,26h1v1h-1zM20,26h1v1h-1zM24,26h1v1h-1zM25,26h1v1h-1zM27,26h1v1h-1zM28,26h1v1h-1zM29,26h1v1h-1zM1,27h1v1h-1zM3,27h1v1h-1zM4,27h1v1h-1zM5,27h1v1h-1zM7,27h1v1h-1zM9,27h1v1h-1zM13,27h1v1h-1zM21,27h1v1h-1zM24,27h1v1h-1zM25,27h1v1h-1zM26,27h1v1h-1zM29,27h1v1h-1zM1,28h1v1h-1zM7,28h1v1h-1zM11,28h1v1h-1zM12,28h1v1h-1zM15,28h1v1h-1zM16,28h1v1h-1zM17,28h1v1h-1zM18,28h1v1h-1zM19,28h1v1h-1zM21,28h1v1h-1zM22,28h1v1h-1zM24,28h1v1h-1zM28,28h1v1h-1zM1,29h1v1h-1zM2,29h1v1h-1zM3,29h1v1h-1zM4,29h1v1h-1zM5,29h1v1h-1zM6,29h1v1h-1zM7,29h1v1h-1zM9,29h1v1h-1zM11,29h1v1h-1zM12,29h1v1h-1zM14,29h1v1h-1zM17,29h1v1h-1zM18,29h1v1h-1zM20,29h1v1h-1zM21,29h1v1h-1zM22,29h1v1h-1zM23,29h1v1h-1zM25,29h1v1h-1zM26,29h1v1h-1zM28,29h1v1h-1zM29,29h1v1h-1z" fill="#14241f"/></svg>';
  var QR_URL = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(QR_SVG);
  function qrImage() {
    return new Promise(function (ok) { var im = new Image(); im.onload = function () { ok(im); }; im.onerror = function () { ok(null); }; im.src = QR_URL; });
  }
  /* A PNG of the canvas with a footer strip: mark on the left, QR on the right */
  function brandCanvas(src, done) {
    qrImage().then(function (qr) {
      var w = src.width, foot = Math.max(56, Math.round(w * 0.075)), cv = document.createElement('canvas');
      cv.width = w; cv.height = src.height + foot;
      var c = cv.getContext('2d');
      c.fillStyle = '#fff'; c.fillRect(0, 0, cv.width, cv.height); c.drawImage(src, 0, 0);
      c.strokeStyle = '#e3e8e4'; c.lineWidth = Math.max(1, Math.round(w / 1200)); c.beginPath(); c.moveTo(0, src.height + 0.5); c.lineTo(w, src.height + 0.5); c.stroke();
      var q = Math.round(foot * 0.78), pad = Math.round(foot * 0.11);
      if (qr) c.drawImage(qr, w - pad - q, src.height + (foot - q) / 2, q, q);
      c.fillStyle = '#9a8bc7'; c.textBaseline = 'middle';
      c.font = '600 ' + Math.round(foot * 0.3) + 'px "DM Sans", system-ui, sans-serif';
      c.fillText(MARK, pad * 2, src.height + foot / 2);
      cv.toBlob(done, 'image/png');
    });
  }
  /* Footer and faint watermark for printed / Word documents */
  function brandHtml() {
    return '<div class="pasero-wm" aria-hidden="true">Pasero</div><div class="pasero-foot"><img src="' + QR_URL + '" width="64" height="64" alt="pasero.app">' +
      '<span>' + MARK + '<br><a href="https://pasero.app/?src=tool-export">https://pasero.app</a></span></div>';
  }
  var BRAND_CSS = '.pasero-foot{display:flex;align-items:center;gap:12px;margin-top:28px;padding-top:10px;border-top:1px solid #e3e8e4;color:#9a8bc7;font-size:10pt}' +
    '.pasero-foot a{color:#9a8bc7}.pasero-wm{position:fixed;top:42%;left:0;right:0;text-align:center;font:700 96pt/1 "DM Sans",sans-serif;color:rgba(111,88,160,.06);transform:rotate(-24deg);pointer-events:none}';

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; });
  }

  /* Parse pasted spreadsheet text into rows of cells */
  function parseTable(text) {
    var lines = String(text || '').replace(/\r\n?/g, '\n').split('\n');
    while (lines.length && !lines[lines.length - 1].trim()) lines.pop();
    var sample = lines.slice(0, 5).join('\n');
    var delim = sample.indexOf('\t') >= 0 ? '\t' : (sample.indexOf(';') >= 0 && sample.indexOf(',') < 0 ? ';' : (sample.indexOf(',') >= 0 ? ',' : null));
    return lines.map(function (line) {
      if (delim) return line.split(delim).map(function (c) { return c.trim().replace(/^"(.*)"$/, '$1'); });
      return line.trim() ? line.trim().split(/\s+/) : [];
    });
  }

  /* Render on input, on language change, and once on load */
  function live(root, fn) {
    var el = typeof root === 'string' ? document.querySelector(root) : root;
    if (!el) return;
    el.addEventListener('input', fn);
    el.addEventListener('change', fn);
    onLang(fn);
    fn();
  }

  /* Segmented buttons: <div class="tl-seg" data-seg="name"><button data-v="x"> */
  function seg(name, fn) {
    var box = document.querySelector('[data-seg="' + name + '"]');
    if (!box) return function () { return null; };
    box.addEventListener('click', function (ev) {
      var b = ev.target.closest('button[data-v]'); if (!b) return;
      box.querySelectorAll('button[data-v]').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
      fn && fn(b.getAttribute('data-v'));
    });
    return function () {
      var on = box.querySelector('button[aria-pressed="true"]');
      return on ? on.getAttribute('data-v') : null;
    };
  }

  /* Product screenshots follow the page language, falling back to English */
  function shots() {
    document.querySelectorAll('img[data-shot]').forEach(function (img) {
      var id = img.getAttribute('data-shot'), want = '../assests/shots/' + id + '.' + lang() + '.webp';
      if (img.getAttribute('src') === want) return;
      img.onerror = function () { img.onerror = null; img.src = '../assests/shots/' + id + '.en.webp'; };
      img.src = want;
    });
  }
  onLang(shots);

  function init() { setTitle(); shots(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();

  window.PTools = {
    lang: lang, T: T, onLang: onLang, num: num, val: val, fmt: fmt, plain: plain, fixed: fixed, sup: sup,
    U: U, bestMass: bestMass, bestVol: bestVol, bestMolar: bestMolar,
    copy: copy, save: save, offer: offer, esc: esc, MARK: MARK, brandCanvas: brandCanvas, brandHtml: brandHtml, BRAND_CSS: BRAND_CSS, parseTable: parseTable, live: live, seg: seg
  };
})();
