import os, json, requests

URL = "https://api.groq.com/openai/v1/chat/completions"
HEADERS = {"Authorization": f"Bearer {os.environ['GROQ_API_KEY']}", "Content-Type": "application/json"}
MODEL = "openai/gpt-oss-120b"

tickets = json.load(open("tickets.json", encoding="utf-8"))

ZERO_SHOT = "You are a support-ticket classifier. Classify the user's ticket into Billing, Technical, or Account. Reply with ONLY the category name."
FEW_SHOT = """You are a support-ticket classifier. Classify the user's ticket into Billing, Technical, or Account. Reply with ONLY the category name.

Examples:
Ticket: "My credit card payment failed during checkout." -> Category: Billing
Ticket: "Dashboard charts are not loading on Chrome." -> Category: Technical
Ticket: "How do I change the email address linked to my profile?" -> Category: Account"""

def classify(sys_prompt, text):
    r = requests.post(URL, headers=HEADERS, json={"model": MODEL, "temperature": 0.0, "messages": [{"role": "system", "content": sys_prompt}, {"role": "user", "content": text}]}, timeout=60)
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"].strip()

print("=== ZERO-SHOT EVALUATION ===")
zs = 0
for t in tickets:
    p = classify(ZERO_SHOT, t["text"])
    ok = p.lower() == t["expected"].lower()
    zs += int(ok)
    print(f"Ticket {t['id']}: Expected={t['expected']} | Predicted={p} | Match={ok}")
print(f"Zero-Shot Score: {zs}/5\n")

print("=== FEW-SHOT EVALUATION ===")
fs = 0
for t in tickets:
    p = classify(FEW_SHOT, t["text"])
    ok = p.lower() == t["expected"].lower()
    fs += int(ok)
    print(f"Ticket {t['id']}: Expected={t['expected']} | Predicted={p} | Match={ok}")
print(f"Few-Shot Score: {fs}/5")
