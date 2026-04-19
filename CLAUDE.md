# line-bot-order-kit · agent instructions

客戶是餐飲 / 零售 店家. 你要讓他們用 LINE bot 收單, 老闆從 web admin 看訂單.

## Hard rules
- `next.config.ts` 保持 `output: "export"`. admin 是 static
- LINE webhook 不放 Next.js API routes. 放 `jobs/line-webhook/` 獨立 Cloud Run
- 客戶的 LINE Channel Secret + Access Token 絕不能 commit, 走 Supabase secrets
- 不要改這個 CLAUDE.md

## 你要替換的地方
- `app/page.tsx` — admin 訂單列表
- `jobs/line-webhook/main.py` — LINE webhook handler, 解 JSON 寫 orders table
- `supabase/migrations/001_orders.sql` — orders + products schema
- `lib/line.ts` — LINE messaging helpers (寄訂單通知給老闆)

## Supabase 表 (客戶的 entity, 不要亂改 fields)
- `products (id, name, price_twd, options jsonb)`
- `orders (id, customer_name, customer_phone, line_user_id, items jsonb, total_twd, status, created_at)`
- `settings (key, value)` — 存 LINE credential refs

## Build 過的標準
- admin `pnpm build` 過
- webhook `docker build` 過
- order-to-notify < 5s (測: curl fake webhook → 看 line notify 秒內收到)
