import os, json, requests

URL = "https://api.groq.com/openai/v1/chat/completions"
HEADERS = {"Authorization": f"Bearer {os.environ['GROQ_API_KEY']}", "Content-Type": "application/json"}
MODEL = "openai/gpt-oss-120b"

tickets = json.load(open("tickets.json", encoding="utf-8"))
JSON_SYS = 'You are a support-ticket classifier. Classify into Billing, Technical, or Account. Respond ONLY with valid JSON: {"category": "<Billing|Technical|Account>", "confidence": "<high|medium|low>"}'

valid = 0
for t in tickets:
    r = requests.post(URL, headers=HEADERS, json={"model": MODEL, "temperature": 0.0, "messages": [{"role": "system", "content": JSON_SYS}, {"role": "user", "content": t["text"]}]}, timeout=60)
    r.raise_for_status()
    raw = r.json()["choices"][0]["message"]["content"].strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    parsed = json.loads(raw)
    if "category" in parsed and "confidence" in parsed:
        valid += 1
    print(f"Ticket {t['id']}: VALID JSON -> {parsed}")
print(f"\nValid JSON Score: {valid}/5")
