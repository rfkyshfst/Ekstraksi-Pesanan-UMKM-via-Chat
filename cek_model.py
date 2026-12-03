import os

import requests
from dotenv import load_dotenv

load_dotenv()

api_key = (os.getenv("GEMINI_API_KEY") or "").strip()
if not api_key:
    raise SystemExit("GEMINI_API_KEY belum diisi di berkas .env.")

r = requests.get(
    "https://generativelanguage.googleapis.com/v1beta/models",
    headers={"x-goog-api-key": api_key},
    params={"pageSize": 100},
    timeout=30,
)

if r.status_code != 200:
    raise SystemExit(f"Gagal (HTTP {r.status_code}): {r.text[:300]}")

print("Model yang mendukung generateContent untuk API key kamu:\n")
for m in r.json().get("models", []):
    if "generateContent" in m.get("supportedGenerationMethods", []):
        print(m["name"].replace("models/", ""))
