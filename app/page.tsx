// <!-- CUSTOMIZE --> admin 訂單列表. customer-specific columns 視 products 而定
"use client";
import { useEffect, useState } from "react";
import { createClient } from "@supabase/supabase-js";

const supabase = createClient(
  process.env.NEXT_PUBLIC_SUPABASE_URL!,
  process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY!,
);

type Order = {
  id: string;
  customer_name: string;
  customer_phone: string;
  items: unknown;
  total_twd: number;
  status: string;
  created_at: string;
};

export default function Home() {
  const [orders, setOrders] = useState<Order[]>([]);
  useEffect(() => {
    supabase.from("orders").select("*").order("created_at", { ascending: false })
      .limit(50).then(({ data }) => setOrders((data ?? []) as Order[]));
  }, []);
  return (
    <main className="min-h-screen bg-[#fafafa] p-10">
      <h1 className="font-serif text-4xl">訂單</h1>
      <ul className="mt-8 space-y-2">
        {orders.map((o) => (
          <li key={o.id} className="flex justify-between rounded-lg border bg-white p-4">
            <span>{o.customer_name} · {o.customer_phone}</span>
            <span className="font-mono">NT${o.total_twd}</span>
            <span className="text-xs text-[#a1a1aa]">{o.status}</span>
          </li>
        ))}
      </ul>
    </main>
  );
}
