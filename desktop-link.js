/* "Send me the desktop link" (2026-12): after someone on a phone taps the Android or iPhone download, a small
   sheet offers to email the desktop download link, or to copy it. The download itself is not held back.
   The address goes to one Edge Function that sends one fixed email; the page keeps nothing but "already asked". */
(() => {
  'use strict';
  const ENDPOINT = 'https://gnfxemlrgjwcqxqruzev.supabase.co/functions/v1/pasero-desktop-link';
  const KEY = 'sb_publishable_2MJ_yQEUabbfZr14Tv5gBg_BpJkZ5uU'; // public publishable key
  const LINK = 'https://pasero.app/download.html';
  const SEEN = 'pasero-desktop-link-seen';
  const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  const copy = {
    en: {title:'Get the desktop app too',body:'Data analysis, plasmid maps and sequencing alignment are in the desktop app, and it syncs with your phone. Leave your email and we’ll send you the download link to open on your computer.',label:'Email address',send:'Email me the link',sending:'Sending…',copy:'Copy the link instead',copied:'Link copied',no:'No thanks',note:'Used only to send this one email.',policy:'Privacy policy',invalid:'Please enter a valid email address.',failed:'We couldn’t send it just now. Copy the link instead.',busy:'Too many requests just now. Copy the link instead.',sentTitle:'Sent to {email}',sentBody:'Open that email on your computer and use the link to download the Windows or macOS app. If it hasn’t arrived, check your spam folder.',copiedBody:'Paste it into a note or a message to yourself, then open it on your computer.',ok:'OK',close:'Close'},
    zh: {title:'电脑版也装上吧',body:'数据分析、质粒图谱、测序比对都在电脑版里，并且和手机同步。留个邮箱，我们把电脑版的下载链接发给你，回到电脑上点开就能装',label:'邮箱地址',send:'把链接发到邮箱',sending:'正在发送…',copy:'改为复制链接',copied:'链接已复制',no:'不用了',note:'只用来发这一封邮件',policy:'隐私政策',invalid:'请输入有效的邮箱地址',failed:'暂时发不出去，请改为复制链接',busy:'请求太多了，请改为复制链接',sentTitle:'已发到 {email}',sentBody:'在电脑上打开这封邮件，点里面的链接下载 Windows 或 macOS 版。没收到的话看一下垃圾邮件',copiedBody:'粘贴到备忘录，或者发给自己（比如微信的文件传输助手），再在电脑上打开',ok:'好的',close:'关闭'},
    ja: {title:'パソコン版もどうぞ',body:'データ解析、プラスミドマップ、シーケンスのアラインメントはパソコン版にあり、スマートフォンと同期します。メールアドレスを入力すると、パソコンで開けるダウンロードリンクをお送りします。',label:'メールアドレス',send:'リンクをメールで受け取る',sending:'送信中…',copy:'リンクをコピーする',copied:'リンクをコピーしました',no:'今はしない',note:'このメール 1 通の送信にのみ使用します。',policy:'プライバシーポリシー',invalid:'有効なメールアドレスを入力してください。',failed:'ただいま送信できません。リンクをコピーしてください。',busy:'リクエストが集中しています。リンクをコピーしてください。',sentTitle:'{email} に送信しました',sentBody:'パソコンでそのメールを開き、リンクから Windows 版または macOS 版をダウンロードしてください。届かない場合は迷惑メールフォルダをご確認ください。',copiedBody:'メモや自分宛てのメッセージに貼り付けて、パソコンで開いてください。',ok:'OK',close:'閉じる'}
  };
  const store = {
    get(key) { try { return window.localStorage.getItem(key); } catch (_) { return null; } },
    set(key, value) { try { window.localStorage.setItem(key, value); } catch (_) {} }
  };
  const lang = () => { const v = document.documentElement.lang.toLowerCase(); return v.startsWith('zh') ? 'zh' : v.startsWith('ja') ? 'ja' : 'en'; };
  const t = () => copy[lang()];
  const onPhone = () => /Android|iPhone|iPad|iPod/.test(navigator.userAgent || '') || (/Macintosh/.test(navigator.userAgent || '') && navigator.maxTouchPoints > 1);
  const count = (via) => { try { window.va && window.va('event', { name: 'DesktopLink', data: { via } }); } catch (_) {} };
  const el = (tag, className, text) => { const node = document.createElement(tag); if (className) node.className = className; if (text != null) node.textContent = text; return node; };

  let root = null, lastFocus = null;

  function close() {
    if (!root) return;
    root.remove(); root = null;
    document.removeEventListener('keydown', onKey, true);
    if (lastFocus && lastFocus.focus) { try { lastFocus.focus(); } catch (_) {} }
  }
  function onKey(event) { if (event.key === 'Escape') { event.preventDefault(); close(); } }

  async function copyLink() {
    try { await navigator.clipboard.writeText(LINK); return true; } catch (_) {}
    try {
      const area = el('textarea'); area.value = LINK; area.setAttribute('readonly', ''); area.style.position = 'fixed'; area.style.opacity = '0';
      document.body.appendChild(area); area.select(); const ok = document.execCommand('copy'); area.remove(); return ok;
    } catch (_) { return false; }
  }

  function done(panel, title, body) {
    const text = t();
    panel.replaceChildren();
    const heading = el('h3', 'dl-link-done', title); heading.id = 'dl-link-title'; heading.tabIndex = -1;
    const ok = el('button', 'dl-btn dl-link-wide', text.ok); ok.type = 'button'; ok.addEventListener('click', close);
    panel.append(heading, el('p', 'dl-link-body', body), ok);
    heading.focus();
  }

  function open() {
    if (root) return;
    store.set(SEEN, '1');  // asked once; closing it is an answer
    const text = t();
    lastFocus = document.activeElement;
    root = el('div', 'dl-link');
    const panel = el('div', 'dl-link-panel');
    panel.setAttribute('role', 'dialog'); panel.setAttribute('aria-modal', 'true'); panel.setAttribute('aria-labelledby', 'dl-link-title');
    const heading = el('h3', '', text.title); heading.id = 'dl-link-title';
    const form = el('form', 'dl-link-form'); form.noValidate = true;
    const label = el('label', 'dl-link-label', text.label); label.htmlFor = 'dl-link-email';
    const input = el('input'); input.id = 'dl-link-email'; input.type = 'email'; input.name = 'email'; input.inputMode = 'email'; input.autocomplete = 'email'; input.maxLength = 254; input.required = true; input.placeholder = 'you@university.ac.jp';
    const send = el('button', 'dl-btn dl-link-wide', text.send); send.type = 'submit';
    const status = el('p', 'dl-link-status'); status.setAttribute('role', 'status'); status.setAttribute('aria-live', 'polite');
    const copyButton = el('button', 'dl-link-plain', text.copy); copyButton.type = 'button';
    const no = el('button', 'dl-link-plain dl-link-quiet', text.no); no.type = 'button';
    const note = el('p', 'dl-link-note', text.note + ' ');
    const policy = el('a', '', text.policy); policy.href = 'privacy.html#desktop-link';
    note.append(policy);
    form.append(label, input, send, status);
    panel.append(heading, el('p', 'dl-link-body', text.body), form, copyButton, no, note);
    root.append(panel);
    root.addEventListener('click', (event) => { if (event.target === root) close(); });
    no.addEventListener('click', close);
    copyButton.addEventListener('click', async () => {
      if (await copyLink()) { count('copy'); done(panel, t().copied, t().copiedBody); }
      else { status.textContent = LINK; }  // nothing to copy with: show it so it can be selected
    });
    form.addEventListener('submit', async (event) => {
      event.preventDefault();
      const email = input.value.trim();
      if (!EMAIL_RE.test(email) || email.length > 254) { status.dataset.tone = 'error'; status.textContent = t().invalid; input.focus(); return; }
      send.disabled = true; send.textContent = t().sending; delete status.dataset.tone; status.textContent = '';
      let result = 0;
      try {
        const response = await fetch(ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json', apikey: KEY, Authorization: 'Bearer ' + KEY }, body: JSON.stringify({ email, lang: lang() }) });
        result = response.status;
      } catch (_) { result = 0; }
      if (!root) return;
      if (result === 200) { count('email'); done(panel, t().sentTitle.replace('{email}', email), t().sentBody); return; }
      send.disabled = false; send.textContent = t().send; status.dataset.tone = 'error';
      status.textContent = result === 400 ? t().invalid : result === 429 ? t().busy : t().failed;
    });
    document.body.append(root);
    document.addEventListener('keydown', onKey, true);
    heading.tabIndex = -1; heading.focus();
  }

  // Only on a phone or tablet, only after a mobile download was tapped, only once.
  document.addEventListener('click', (event) => {
    const link = event.target && event.target.closest && event.target.closest('#platform-mobile a.dl-btn, #one-main.release-download');
    if (!link || link.getAttribute('aria-disabled') === 'true' || !link.getAttribute('href')) return;
    if (!onPhone() || store.get(SEEN)) return;
    // after the download or the App Store has had the tap; it is there when they come back to the page
    window.setTimeout(open, 700);
  });
  window.PaseroDesktopLink = { open };  // for the preview and for tests
})();
