# 校園網路報告（Supabase 身分認證）

靜態登入頁部署於 GitHub Pages；報告內容與架構圖 PDF 存放在 Supabase，
由 RLS 限制只有白名單帳號能讀取，因此 repo 公開也不會洩漏內容。

## 設定步驟
1. 建立 Supabase 專案，SQL Editor 執行 `supabase/schema.sql`，並取消註解最後一行加入白名單信箱。
2. Authentication → Providers → Email：**關閉 Allow new users to sign up**；到 Users 手動新增帳號（Auto Confirm）。
3. 將 Project URL 與 anon key 填入 `config.js`。
4. 本機上傳內容（需 service_role key，切勿提交）：
   `python scripts/seed.py <報告.html> <附件三.pdf>`
5. GitHub Pages：Settings → Pages → Deploy from branch `main` / root。
6. Supabase Authentication → URL Configuration：Site URL 設為 Pages 網址。
