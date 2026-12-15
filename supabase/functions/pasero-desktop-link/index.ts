// pasero-desktop-link: emails the desktop download link to an address typed on the download page.
// It sends one fixed email (three languages) and nothing else: no text from the request goes into it.
//
// Secrets (Supabase > Edge Functions > Secrets), never in code:
//   RESEND_API_KEY     a Resend API key that may send from pasero.app
// Without it the function answers 503 and the page falls back to "copy the link".
// DESKTOP_LINK_FROM (optional, not a secret) replaces the sender below.
//
// Limits: one email per address per day; a few per IP per hour; a daily cap overall.
// What is kept: a count row per email (table desktop_link_sends). No address. The HMAC codes used for the
// limits are blanked after two days.

const LINK = "https://pasero.app/download.html";
const FROM = "Pasero | 雀角 <hello@pasero.app>";  // pasero.app is the domain verified in Resend
const PER_IP_PER_HOUR = 5;
const PER_DAY_TOTAL = 300;
const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
const ALLOWED_ORIGINS = [/^https:\/\/(www\.)?pasero\.app$/, /^https:\/\/pasero-[a-z0-9-]+-hongyang9710-6224s-projects\.vercel\.app$/, /^http:\/\/localhost(:\d+)?$/, /^http:\/\/127\.0\.0\.1(:\d+)?$/];

type Lang = "en" | "zh" | "ja";
const MAIL: Record<Lang, { subject: string; hello: string; lead: string; button: string; after: string; why: string }> = {
  en: {
    subject: "Your Pasero desktop download link",
    hello: "Hello,",
    lead: "Here is the link to the Pasero desktop app you asked for on your phone:",
    button: "Download for Windows or macOS",
    after: "After installing, open Sync on the computer and scan the code with your phone. Your notes, plasmids and cells then stay in step on both.",
    why: "You are receiving this because this address was entered on pasero.app. If that wasn't you, ignore this email; we won't send another.",
  },
  zh: {
    subject: "雀角电脑版的下载链接",
    hello: "你好，",
    lead: "这是你刚才在手机上要的雀角电脑版下载链接：",
    button: "下载 Windows / macOS 版",
    after: "装好后在电脑上打开「同步」，用手机扫一下，笔记、质粒和细胞就会在两边保持一致。",
    why: "收到这封邮件是因为有人在 pasero.app 填了这个邮箱。不是你的话，忽略就好，我们不会再发。",
  },
  ja: {
    subject: "Pasero パソコン版のダウンロードリンク",
    hello: "こんにちは。",
    lead: "スマートフォンからご依頼いただいた、Pasero パソコン版のダウンロードリンクです。",
    button: "Windows 版 / macOS 版をダウンロード",
    after: "インストール後、パソコンで「同期」を開き、スマートフォンでコードを読み取ってください。ノート、プラスミド、細胞が両方で同じ状態に保たれます。",
    why: "このメールは、pasero.app でこのアドレスが入力されたためお送りしています。お心当たりがない場合は破棄してください。再送はいたしません。",
  },
};

function cors(origin: string | null): Record<string, string> {
  const allowed = origin && ALLOWED_ORIGINS.some((pattern) => pattern.test(origin)) ? origin : "https://pasero.app";
  return {
    "Access-Control-Allow-Origin": allowed,
    "Access-Control-Allow-Methods": "POST, OPTIONS",
    "Access-Control-Allow-Headers": "authorization, apikey, content-type",
    "Vary": "Origin",
  };
}

function reply(status: number, body: Record<string, unknown>, origin: string | null): Response {
  return new Response(JSON.stringify(body), { status, headers: { ...cors(origin), "Content-Type": "application/json" } });
}

async function hmac(secret: string, value: string): Promise<string> {
  const key = await crypto.subtle.importKey("raw", new TextEncoder().encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const signed = await crypto.subtle.sign("HMAC", key, new TextEncoder().encode(value));
  return Array.from(new Uint8Array(signed)).map((byte) => byte.toString(16).padStart(2, "0")).join("");
}

export function mailBody(lang: Lang): { subject: string; html: string; text: string } {
  const m = MAIL[lang];
  const text = `${m.hello}\n\n${m.lead}\n${LINK}\n\n${m.after}\n\n${m.why}\n`;
  const html = `<!doctype html><html lang="${lang === "zh" ? "zh-CN" : lang}"><body style="margin:0;padding:24px;background:#f4f7f3;font-family:-apple-system,'Segoe UI',Roboto,'Noto Sans SC','Hiragino Sans',sans-serif;color:#14241f">` +
    `<div style="max-width:520px;margin:0 auto;padding:28px 26px;background:#ffffff;border-radius:16px;font-size:16px;line-height:1.65">` +
    `<p style="margin:0 0 12px">${m.hello}</p><p style="margin:0 0 18px">${m.lead}</p>` +
    `<p style="margin:0 0 18px"><a href="${LINK}" style="display:inline-block;padding:12px 22px;border-radius:999px;background:#13241d;color:#ffffff;font-weight:600;text-decoration:none">${m.button}</a></p>` +
    `<p style="margin:0 0 18px;font-size:14px;color:#44554c">${LINK}</p><p style="margin:0 0 22px">${m.after}</p>` +
    `<p style="margin:0;font-size:13px;line-height:1.55;color:#5b6b62">${m.why}</p></div></body></html>`;
  return { subject: m.subject, html, text };
}

Deno.serve(async (request) => {
  const origin = request.headers.get("origin");
  if (request.method === "OPTIONS") return new Response(null, { status: 204, headers: cors(origin) });
  if (request.method !== "POST") return reply(405, { error: "method" }, origin);

  let payload: { email?: unknown; lang?: unknown };
  try { payload = await request.json(); } catch { return reply(400, { error: "invalid" }, origin); }
  const email = typeof payload.email === "string" ? payload.email.trim().toLowerCase() : "";
  const lang: Lang = payload.lang === "zh" || payload.lang === "ja" ? payload.lang : "en";
  if (!EMAIL_RE.test(email) || email.length > 254 || /[\r\n<>]/.test(email)) return reply(400, { error: "invalid" }, origin);

  const resendKey = Deno.env.get("RESEND_API_KEY");
  const from = Deno.env.get("DESKTOP_LINK_FROM") || FROM;
  const url = Deno.env.get("SUPABASE_URL");
  const service = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY");
  if (!resendKey || !from || !url || !service) return reply(503, { error: "not_configured" }, origin);

  const rest = `${url}/rest/v1/desktop_link_sends`;
  const headers = { apikey: service, Authorization: `Bearer ${service}`, "Content-Type": "application/json" };
  const ip = (request.headers.get("x-forwarded-for") || "").split(",")[0].trim() || "unknown";
  const [emailHash, ipHash] = await Promise.all([hmac(service, "email:" + email), hmac(service, "ip:" + ip)]);
  const now = Date.now();
  const iso = (msAgo: number) => new Date(now - msAgo).toISOString();
  const HOUR = 3600_000, DAY = 24 * HOUR;

  async function countWhere(filter: string): Promise<number> {
    const response = await fetch(`${rest}?select=id&${filter}`, { method: "HEAD", headers: { ...headers, Prefer: "count=exact" } });
    if (!response.ok) throw new Error("count " + response.status);
    const total = (response.headers.get("content-range") || "").split("/")[1];
    return Number.parseInt(total || "0", 10) || 0;
  }

  try {
    // the limit codes are not kept past two days; the rows stay as a count
    await fetch(`${rest}?created_at=lt.${iso(2 * DAY)}&email_hash=not.is.null`, { method: "PATCH", headers, body: JSON.stringify({ email_hash: null, ip_hash: null }) });
    // Already sent to this address today: answer as if sent, so the form says nothing about an address and cannot be used to send repeats.
    if (await countWhere(`email_hash=eq.${emailHash}&created_at=gte.${iso(DAY)}`) > 0) return reply(200, { ok: true }, origin);
    if (await countWhere(`ip_hash=eq.${ipHash}&created_at=gte.${iso(HOUR)}`) >= PER_IP_PER_HOUR) return reply(429, { error: "busy" }, origin);
    if (await countWhere(`created_at=gte.${iso(DAY)}`) >= PER_DAY_TOTAL) return reply(429, { error: "busy" }, origin);
  } catch (_error) {
    return reply(503, { error: "unavailable" }, origin);  // never send when the limits cannot be checked
  }

  const mail = mailBody(lang);
  const sent = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { Authorization: `Bearer ${resendKey}`, "Content-Type": "application/json" },
    body: JSON.stringify({ from, to: [email], subject: mail.subject, html: mail.html, text: mail.text }),
  });
  if (!sent.ok) {
    console.error("resend", sent.status);  // the status only: never the address
    return reply(502, { error: "send_failed" }, origin);
  }
  await fetch(rest, { method: "POST", headers: { ...headers, Prefer: "return=minimal" }, body: JSON.stringify({ lang, email_hash: emailHash, ip_hash: ipHash }) });
  return reply(200, { ok: true }, origin);
});
