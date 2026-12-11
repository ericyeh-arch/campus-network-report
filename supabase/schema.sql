-- 在 Supabase SQL Editor 執行一次
create table if not exists public.allowed_users (
  email text primary key
);
create table if not exists public.report (
  id int primary key default 1 check (id = 1),
  html text not null,
  updated_at timestamptz default now()
);
alter table public.allowed_users enable row level security;
alter table public.report enable row level security;

-- 使用者只能查自己是否在白名單
drop policy if exists "self allowlist" on public.allowed_users;
create policy "self allowlist" on public.allowed_users
  for select to authenticated using (email = (auth.jwt() ->> 'email'));

-- 僅白名單帳號可讀報告；寫入只能用 service_role（不開 policy）
drop policy if exists "allowlisted read" on public.report;
create policy "allowlisted read" on public.report
  for select to authenticated using (
    exists (select 1 from public.allowed_users a where a.email = (auth.jwt() ->> 'email'))
  );

-- 私有 Storage bucket 存放架構圖 PDF
insert into storage.buckets (id, name, public) values ('report-files','report-files',false)
  on conflict (id) do nothing;
drop policy if exists "allowlisted files" on storage.objects;
create policy "allowlisted files" on storage.objects
  for select to authenticated using (
    bucket_id = 'report-files' and
    exists (select 1 from public.allowed_users a where a.email = (auth.jwt() ->> 'email'))
  );

-- 加入白名單（改成你的信箱）
-- insert into public.allowed_users(email) values ('ericyeh@ntsu.edu.tw');

-- 專案未自動授權新表給登入角色，需明確授權
grant select on public.report, public.allowed_users to authenticated;
