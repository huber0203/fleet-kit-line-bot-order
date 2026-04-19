# line-bot-order-kit

LINE Messaging API webhook + Next.js admin + Supabase orders table.
餐飲 / 零售 最常用 pattern.

## 使用方式

99agent fleet agent 會:
1. 讀客戶的 intake spec(商品品項 + 付款方式 + 通知 target)
2. Clone 這個 kit
3. 把 `<!-- CUSTOMIZE -->` 換成客戶的商品/付款/LINE credential
4. 建 Supabase `orders` + `products` migration
5. LINE webhook 部到 Cloud Run (jobs/line-webhook/Dockerfile)
6. Admin 部到 GCS bucket (static export)
