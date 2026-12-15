-- "Send me the desktop link" (download page, 2026-12). One row per email sent, so the emails can be counted.
-- No address is stored. email_hash / ip_hash are HMAC codes used only to limit repeats; the function blanks
-- them after two days, leaving the row as a count.
create table if not exists public.desktop_link_sends (
  id bigint generated always as identity primary key,
  created_at timestamptz not null default now(),
  lang text not null check (lang in ('en', 'zh', 'ja')),
  email_hash text,
  ip_hash text
);
create index if not exists desktop_link_sends_created_at on public.desktop_link_sends (created_at);
create index if not exists desktop_link_sends_email_hash on public.desktop_link_sends (email_hash) where email_hash is not null;
-- Only the Edge Function (service role) reads or writes it: row level security on, no policies.
alter table public.desktop_link_sends enable row level security;
revoke all on public.desktop_link_sends from anon, authenticated;
