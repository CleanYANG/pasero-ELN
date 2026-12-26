/* Vercel Web Analytics for pasero.app (no cookies; see privacy.html, section on the website).
   - A channel tag from a launch link (?src=reddit, kept by source-tag.js for this tab only) is passed on
     as utm_source, so visits can be counted per channel. Nothing else is added.
   - A download click is counted as a "Download" event with the platform (windows / macos / android / ios = App Store link).
     The file itself still comes straight from GitHub Releases. */
window.va = window.va || function () { (window.vaq = window.vaq || []).push(arguments); };
window.va('beforeSend', function (event) {
  try {
    var tag = window.PaseroSource && window.PaseroSource();
    if (tag && event && event.url) {
      var url = new URL(event.url);
      url.searchParams.set('utm_source', tag);
      event.url = url.toString();
    }
  } catch (e) {}
  return event;
});
document.addEventListener('click', function (event) {
  var link = event.target && event.target.closest && event.target.closest('.release-download');
  if (!link || link.getAttribute('aria-disabled') === 'true') return;
  var platform = link.getAttribute('data-release-platform');
  if (!/^(windows|macos|android|ios)$/.test(platform || '')) return;
  try { window.va('event', { name: 'Download', data: { platform: platform } }); } catch (e) {}
}, true);
