/* Runs inside the figure canvas frame (figure/app.html), added by figure-page.js.
   Exports (PNG, SVG, share) get a QR code to pasero.app in the bottom-right corner, next to the canvas's own
   "Made with Pasero · pasero.app" mark. The canvas code is generated from the desktop app and sealed in a closure,
   so this hooks fabric's toDataURL / toSVG: when the export mark is on the canvas (only during an export), the QR is
   slipped in for that one render, without canvas events, so undo history and autosave never see it. */
(function () {
  'use strict';
  if (typeof fabric === 'undefined' || window.__paseroQr) return;
  window.__paseroQr = true;
  var MARK = 'Made with Pasero · pasero.app';
  // QR modules (https://pasero.app/?src=tool-export), drawn into a bitmap so PNG and SVG exports both carry it
  var ROWS = '0000000000000000000000000000000,0111111100011001000110011111110,0100000101110010000010010000010,0101110100100000100011010111010,0101110100101010000011010111010,0101110101011110011010010111010,0100000100001101101111010000010,0111111101010101010101011111110,0000000000100000111100000000000,0101010100110000001000000100100,0100010001100110011101010010010,0010101100010101010000011101110,0110001011001111001001110000100,0010100101011101001010110010110,0111000010100001010000110010010,0110010100100010001000101010110,0010100011100000011101011010100,0110001110110100111011011010110,0001100001101010010000110011010,0101011101110101011001101100110,0011010011111011101110111010100,0100101111010101001001111100000,0000000001010101010001000101110,0111111100000110010011010110110,0100000100011100101001000110010,0101110101110100101101111100010,0101110100110110010010001101110,0101110101000100000001001110010,0100000100011001111101101000100,0111111101011010011011110110110,0000000000000000000000000000000'.split(',');
  var M = 12, n = ROWS.length, bm = document.createElement('canvas');
  bm.width = bm.height = n * M;
  var g = bm.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, bm.width, bm.height); g.fillStyle = '#14241f';
  ROWS.forEach(function (r, y) { for (var x = 0; x < r.length; x++) if (r[x] === '1') g.fillRect(x * M, y * M, M, M); });
  var img = new Image(), ready = false;
  img.onload = function () { ready = true; };
  img.src = bm.toDataURL('image/png');
  function withQr(c, run) {
    var objs = c._objects || [];
    var mark = null, credit = false;
    objs.forEach(function (o) { if (o && (o.type === "text" || o.type === "i-text")) { if (o.text === MARK) mark = o; else if (/^Icons: /.test(o.text || '')) credit = true; } });
    if (!mark || !ready) return run();
    var w = c.getWidth() / (c.getZoom() || 1), h = c.getHeight() / (c.getZoom() || 1), side = Math.min(w, h);
    var q = Math.max(56, Math.round(side * 0.075)), lift = credit ? Math.round((mark.fontSize || 14) * 1.6) : 0;
    var qr = new fabric.Image(img, { left: w - 10, top: h - 10 - lift, originX: 'right', originY: 'bottom',
      scaleX: q / img.width, scaleY: q / img.height, selectable: false, evented: false });
    qr.canvas = c; objs.push(qr);
    try { return run(); } finally {
      var i = objs.indexOf(qr); if (i >= 0) objs.splice(i, 1);
      // the mark is there only during an export: tell the page around the canvas, which offers Pasero
      setTimeout(function () { var t = document.getElementById('toast'); if (t) t.classList.remove('show'); }, 0);  // the card replaces the canvas's own note
      clearTimeout(withQr.t); withQr.t = setTimeout(function () { try { parent.postMessage({ type: 'pasero-exported' }, location.origin); } catch (e) {} }, 700);
    }
  }
  ['toDataURL', 'toSVG'].forEach(function (name) {
    var orig = fabric.StaticCanvas.prototype[name];
    if (typeof orig !== 'function') return;
    fabric.StaticCanvas.prototype[name] = function () { var self = this, args = arguments; return withQr(self, function () { return orig.apply(self, args); }); };
  });
})();
