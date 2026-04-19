"""LINE Messaging API webhook. Runs on Cloud Run.

Flow:
  LINE → POST /webhook with signed JSON
  → parse events
  → if text message: try match menu, write to orders table if matches
  → reply to user via LINE Messaging API
"""
# <!-- CUSTOMIZE --> menu matching logic goes here per-customer
from fastapi import FastAPI, Request, HTTPException
import os, hmac, hashlib, base64
import httpx
from supabase import create_client

app = FastAPI()

LINE_SECRET = os.environ["LINE_CHANNEL_SECRET"]
LINE_TOKEN = os.environ["LINE_CHANNEL_ACCESS_TOKEN"]
sb = create_client(os.environ["SUPABASE_URL"], os.environ["SUPABASE_SERVICE_ROLE_KEY"])


def verify_sig(body: bytes, signature: str) -> bool:
    mac = hmac.new(LINE_SECRET.encode(), body, hashlib.sha256).digest()
    return hmac.compare_digest(base64.b64encode(mac).decode(), signature)


@app.post("/webhook")
async def webhook(req: Request):
    body = await req.body()
    sig = req.headers.get("x-line-signature", "")
    if not verify_sig(body, sig):
        raise HTTPException(401, "bad signature")
    data = await req.json()
    for ev in data.get("events", []):
        if ev["type"] == "message" and ev["message"]["type"] == "text":
            # <!-- CUSTOMIZE --> parse text → match products → create order
            sb.table("orders").insert({
                "line_user_id": ev["source"]["userId"],
                "customer_name": "LINE 使用者",
                "customer_phone": "",
                "items": [],
                "total_twd": 0,
                "status": "pending",
            }).execute()
    return {"ok": True}


@app.get("/health")
def health(): return {"ok": True}
