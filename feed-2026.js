/* Feature feed + detail pages (2026-12-29): language-aware attributes and screenshots, filter tabs, search, gallery. */
(function () {
  'use strict';
  function lang() {
    var l = (document.documentElement.lang || 'en').toLowerCase();
    return l.indexOf('zh') === 0 ? 'zh' : l.indexOf('ja') === 0 ? 'ja' : 'en';
  }
  // pasero-i18n.js swaps text; these attributes and screenshots follow the language here.
  function applyLang() {
    var l = lang();
    document.querySelectorAll('[data-en-ph]').forEach(function (el) { el.placeholder = el.getAttribute('data-' + l + '-ph') || el.getAttribute('data-en-ph'); });
    document.querySelectorAll('[data-en-alt]').forEach(function (el) { el.alt = el.getAttribute('data-' + l + '-alt') || el.getAttribute('data-en-alt'); });
    document.querySelectorAll('[data-en-label]').forEach(function (el) { el.setAttribute('aria-label', el.getAttribute('data-' + l + '-label') || el.getAttribute('data-en-label')); });
    document.querySelectorAll('img[data-shot]').forEach(function (el) {
      var src = 'assests/shots/' + el.getAttribute('data-shot') + '.' + l + '.webp';
      if (el.getAttribute('src') !== src) {
        el.onerror = function () { el.onerror = null; el.src = 'assests/shots/' + el.getAttribute('data-shot') + '.en.webp'; };
        el.src = src;
      }
    });
  }
  applyLang();
  new MutationObserver(applyLang).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });

  // Feed: category tabs and search only fade what doesn't fit; nothing is hidden or reordered.
  var grid = document.getElementById('fd-grid');
  if (grid) {
    var items = Array.prototype.slice.call(document.querySelectorAll('[data-cats]'));
    var tabs = Array.prototype.slice.call(document.querySelectorAll('.fd-tab'));
    var q = document.getElementById('fd-q'), empty = document.getElementById('fd-empty');
    var cat = 'all';
    function run() {
      var words = (q.value || '').trim().toLowerCase(), shown = 0;
      items.forEach(function (el) {
        var cats = (el.getAttribute('data-cats') || '').split(' ');
        var text = ((el.getAttribute('data-words') || '') + ' ' + el.textContent).toLowerCase();
        var ok = (cat === 'all' || cats.indexOf(cat) >= 0 || cats.indexOf('all') >= 0) && (!words || text.indexOf(words) >= 0);
        el.classList.toggle('fd-dim', !ok);
        if (ok) shown++;
      });
      empty.hidden = shown > 0;
    }
    tabs.forEach(function (b) {
      b.addEventListener('click', function () {
        cat = b.getAttribute('data-cat');
        tabs.forEach(function (o) { o.setAttribute('aria-pressed', String(o === b)); });
        run();
      });
    });
    q.addEventListener('input', run);
  }

  // Detail: swipeable gallery with a counter and thumbnails.
  var slides = document.getElementById('fd-slides');
  if (slides) {
    var count = document.getElementById('fd-count');
    var thumbs = Array.prototype.slice.call(document.querySelectorAll('.fd-thumb'));
    var total = thumbs.length;
    function current() { return Math.round(slides.scrollLeft / Math.max(1, slides.clientWidth)) + 1; }
    function mark() {
      var n = Math.min(total, Math.max(1, current()));
      count.textContent = n + ' / ' + total;
      thumbs.forEach(function (t, i) { if (i === n - 1) t.setAttribute('aria-current', 'true'); else t.removeAttribute('aria-current'); });
    }
    var still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    function go(n) { slides.scrollTo({ left: (n - 1) * slides.clientWidth, behavior: still ? 'auto' : 'smooth' }); }
    slides.addEventListener('scroll', function () { window.requestAnimationFrame(mark); }, { passive: true });
    thumbs.forEach(function (t) { t.addEventListener('click', function () { go(+t.getAttribute('data-go')); }); });
    slides.setAttribute('tabindex', '0');
    slides.setAttribute('aria-label', 'Screenshots');
    slides.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { e.preventDefault(); go(Math.min(total, current() + 1)); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); go(Math.max(1, current() - 1)); }
    });
  }
})();
