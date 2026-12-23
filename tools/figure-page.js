/* Pasero figure canvas page: keeps the canvas frame in the page language and sized to the window.
   The canvas itself (figure/app.html) runs in the browser and only reads its own icon files. */
(function () {
  'use strict';
  var frame = document.getElementById('figureFrame');
  if (!frame) return;
  function lang() {
    try { var l = window.PaseroI18n && window.PaseroI18n.getLanguage(); return l === 'zh' || l === 'ja' ? l : 'en'; } catch (e) { return 'en'; }
  }
  // The canvas fills what is left of the window under the title line (the page below starts after one screen).
  function size() {
    var top = frame.getBoundingClientRect().top + (window.scrollY || 0);
    var small = window.innerWidth <= 760;
    frame.style.height = Math.max(small ? 440 : 520, Math.round(window.innerHeight - top - (small ? 8 : 14))) + 'px';
  }
  size();
  window.addEventListener('resize', size);
  window.addEventListener('load', size);
  var current = lang();
  frame.src = 'figure/app.html?lang=' + current;
  function tell() {
    var l = lang();
    if (l === current) return;
    current = l;
    size();
    try { frame.contentWindow.postMessage({ type: 'pasero-lang', lang: l }, location.origin); } catch (e) { /* frame not ready */ }
  }
  document.addEventListener('pasero:language', tell);
  if (window.MutationObserver && document.body) {
    new MutationObserver(tell).observe(document.body, { attributes: true, attributeFilter: ['data-pasero-language'] });
  }
})();
