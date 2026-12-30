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
    document.querySelectorAll('img[data-src-en]').forEach(function (el) {
      var src = (l === 'zh' && el.getAttribute('data-src-zh')) || (l === 'ja' && el.getAttribute('data-src-ja')) || el.getAttribute('data-src-en');
      if (el.getAttribute('src') !== src) el.src = src;
    });
    document.querySelectorAll('source[data-srcset-en]').forEach(function (el) {
      var src = (l === 'zh' && el.getAttribute('data-srcset-zh')) || (l === 'ja' && el.getAttribute('data-srcset-ja')) || el.getAttribute('data-srcset-en');
      if (el.getAttribute('srcset') !== src) el.srcset = src;
    });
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
    var tabs = Array.prototype.slice.call(document.querySelectorAll('button.fd-tab'));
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

  // Feed: waterfall layout. Each card spans as many 4px rows as its height, so columns stagger
  // while the reading order stays 1, 2, 3… left to right. Arrows go only between side-by-side neighbours.
  if (grid) {
    var cards = Array.prototype.slice.call(grid.querySelectorAll('.fd-card'));
    function layout() {
      grid.querySelectorAll('.fd-arrow').forEach(function (a) { a.remove(); });
      // Pinterest-style: each card goes, in order, into the column that is shortest so far.
      // Without this script the cards simply stay in the CSS grid.
      var wide = window.innerWidth >= 900, cols = wide ? 4 : 2, gap = wide ? 16 : 10;
      var W = grid.clientWidth, cw = (W - gap * (cols - 1)) / cols, h = [];
      for (var k = 0; k < cols; k++) h.push(0);
      grid.classList.add('fd-masonry');
      cards.forEach(function (c, idx) {
        // On a computer the first two rows go strictly left to right (1 2 3 4, then 5 6 7 8 under them), so the numbers
        // climb like steps. Later cards, and all cards on a phone, go into the shortest column; if that would put the next
        // card to the left of this one at about the same height, the two columns are swapped.
        var col;
        if (wide && idx < cols * 2) col = idx % cols;
        else {
          col = h.indexOf(Math.min.apply(null, h));
          var rest = h.slice(); rest[col] = Infinity;
          var nextCol = rest.indexOf(Math.min.apply(null, rest));
          if (idx < cards.length - 1 && nextCol < col && h[nextCol] - h[col] < 160) col = nextCol;
        }
        c.style.width = cw + 'px';
        c.style.left = col * (cw + gap) + 'px';
        c.style.top = h[col] + 'px';
        h[col] += c.offsetHeight + gap + 4;
      });
      grid.style.height = Math.max.apply(null, h) + 'px';
      var g = grid.getBoundingClientRect();
      for (var i = 0; grid.getAttribute('data-arrows') !== 'off' && i < cards.length - 1; i++) {
        var a = cards[i].getBoundingClientRect(), b = cards[i + 1].getBoundingClientRect();
        if (Math.abs(b.left - a.right) > 40) continue;                 // next card starts a new row: the number shows the order
        var top = Math.max(a.top, b.top), bottom = Math.min(a.bottom, b.bottom);
        if (bottom - top < 40) continue;
        var el = document.createElement('span');
        el.className = 'fd-arrow'; el.setAttribute('aria-hidden', 'true'); el.textContent = '→';
        el.style.left = ((a.right + b.left) / 2 - g.left) + 'px';
        el.style.top = (Math.min(top + 60, (top + bottom) / 2) - g.top) + 'px';
        grid.appendChild(el);
      }
    }
    var t0;
    function later() { clearTimeout(t0); t0 = setTimeout(layout, 60); }
    layout();
    window.addEventListener('resize', later);
    window.addEventListener('load', layout);
    if (document.fonts) document.fonts.ready.then(layout);
    new MutationObserver(later).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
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

/* 12-30: on a computer, each card of a picture-story page fades up slowly as it scrolls into view */
(function(){
  try{
    if(!window.IntersectionObserver||!window.matchMedia)return;
    if(!matchMedia('(min-width:900px)').matches||matchMedia('(prefers-reduced-motion:reduce)').matches)return;
    var els=document.querySelectorAll('.fd-nogallery .fs-role-hero .fs-big,.fd-nogallery .fs-story .fs-tile,.ps-big,.ps-card');
    if(!els.length)return;
    var io=new IntersectionObserver(function(list){
      list.forEach(function(e){if(e.isIntersecting){e.target.classList.add('is-in');io.unobserve(e.target);}});
    },{threshold:.18,rootMargin:'0px 0px -6% 0px'});
    els.forEach(function(el){el.classList.add('fs-reveal');io.observe(el);});
  }catch(e){}
})();

/* 12-30: the "swipe" hint fades once its card has been scrolled sideways */
(function(){
  try{
    document.querySelectorAll('.ps-swipe').forEach(function(hint){
      var art=hint.parentElement&&hint.parentElement.querySelector('.ps-art');
      if(!art)return;
      art.addEventListener('scroll',function(){if(art.scrollLeft>24)hint.classList.add('is-done');},{passive:true});
    });
  }catch(e){}
})();
