/* One device, one button (2026-12). Picks the download for the device in hand; everything else sits under
   "Other devices". Runs in the browser only: device, language and time zone are read here and sent nowhere. */
(() => {
  'use strict';
  const APP_STORE = 'https://apps.apple.com/app/id6831422715';
  const $ = (id) => document.getElementById(id);
  const main = $('one-main'), label = $('one-label'), meta = $('one-meta'), hint = $('one-hint'), warn = $('one-warn'), alt = $('one-alt');
  if (!main) return;
  const ua = navigator.userAgent || '';
  const device = /iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1) ? 'ios'
    : /Android/.test(ua) ? 'android' : /Windows/.test(ua) ? 'windows' : /Macintosh/.test(ua) ? 'macos' : 'other';
  let zone = ''; try { zone = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (_) {}
  // The iPhone app is not on the mainland China App Store. A time zone is a hint, so the App Store stays one tap away.
  const mainland = /^(Asia\/(Shanghai|Urumqi|Chongqing|Harbin|Kashgar)|PRC)$/.test(zone);
  const wechat = /MicroMessenger/i.test(ua);
  let action = null, altAction = null;
  const sendLink = () => window.PaseroDesktopLink && window.PaseroDesktopLink.open();
  const openFold = (id) => { const f = $(id); if (f) { f.open = true; f.scrollIntoView({ block: 'start', behavior: 'smooth' }); } };

  function set(node, text) { node.textContent = text || ''; node.hidden = !text; }
  function platform(name, href) {
    main.href = href; main.dataset.releasePlatform = name; main.classList.add('release-download');
  }
  function draw() {
    const store = window.PaseroRelease; if (!store) return;
    const text = store.text(), release = store.get(), names = { windows: 'Windows', macos: 'macOS', android: 'Android' };
    action = altAction = null; main.classList.remove('release-download'); delete main.dataset.releasePlatform;
    set(warn, wechat && device !== 'ios' ? text.oneWechat : ''); set(alt, ''); set(hint, text.oneFull);
    if (device === 'ios') {
      if (mainland) {
        main.href = '#other-devices'; label.textContent = text.oneSend; action = sendLink;
        set(warn, text.oneNoIos); set(meta, 'Windows · macOS'); set(alt, text.oneIosAlt); altAction = () => { location.href = APP_STORE; };
      } else {
        platform('ios', APP_STORE); label.textContent = text.appStore; set(meta, text.oneIosFree); set(hint, ''); set(alt, text.oneSendAlt); altAction = sendLink;
      }
      return;
    }
    const file = release && release.files[device];
    if (!file || !file.verified || !/^https:/.test(file.url || '')) {
      main.href = '#other-devices'; label.textContent = text.oneOther; action = () => openFold('other-devices'); set(meta, 'Windows · macOS · Android · iPhone'); return;
    }
    platform(device, file.url); label.textContent = text.download + ' ' + names[device];
    set(meta, text.oneFree + ' · ' + Math.round(file.bytes / 1000000) + ' MB');
    if (device === 'android') { set(hint, text.oneApkHint); set(alt, text.oneSendAlt); altAction = sendLink; }
    if (device === 'macos') set(hint, text.oneMac);
  }
  const icon = main.querySelector('svg');
  main.addEventListener('click', (event) => { if (action) { event.preventDefault(); action(); } });
  alt.addEventListener('click', () => altAction && altAction());
  // The app window beside the text: wide screens only, in the page's language.
  const shot = $('one-shot'), wide = window.matchMedia('(min-width:1100px)');
  function picture() {
    if (!wide.matches) return;
    const v = document.documentElement.lang.toLowerCase(), lang = v.startsWith('zh') ? 'zh' : v.startsWith('ja') ? 'ja' : 'en';
    const src = 'assests/shots/d-home.' + lang + '.webp';
    if (shot.getAttribute('src') !== src) shot.src = src;
    shot.hidden = false;
  }
  wide.addEventListener('change', picture);
  const show = () => { draw(); picture(); icon.style.display = action ? 'none' : ''; };
  document.addEventListener('pasero-release', show);

  // Old links keep working: #mobile / #desktop, #beta-signup, #lab-edition and invite links (?ref=).
  function fromLink() {
    const target = { '#mobile': 'other-devices', '#desktop': 'other-devices', '#beta-signup': 'beta-fold', '#lab-edition': 'lab-fold' }[location.hash];
    if (location.hash === '#mobile' && (device === 'android' || device === 'ios')) return;  // the button already is the phone app
    if (target) openFold(target); else if (new URLSearchParams(location.search).get('ref')) $('beta-fold').open = true;
  }
  window.addEventListener('hashchange', fromLink);
  // "Other devices" opens on the kind of device you are not holding.
  if (!location.hash && (device === 'windows' || device === 'macos')) $('tab-mobile').click();
  show(); fromLink();
})();
