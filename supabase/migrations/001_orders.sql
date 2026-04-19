create table if not exists public.products (
  id uuid primary key default gen_random_uuid(),
  name text not null,
  price_twd int not null,
  options jsonb default '[]'::jsonb,
  created_at timestamptz default now()
);

create table if not exists public.orders (
  id uuid primary key default gen_random_uuid(),
  customer_name text,
  customer_phone text,
  line_user_id text,
  items jsonb default '[]'::jsonb,
  total_twd int not null default 0,
  status text not null default 'pending' check (status in ('pending','confirmed','preparing','ready','done','cancelled')),
  created_at timestamptz default now()
);

alter table public.products enable row level security;
alter table public.orders enable row level security;

create policy "products_anon_read" on public.products for select to anon using (true);
create policy "orders_authenticated_all" on public.orders for all to authenticated using (true) with check (true);
