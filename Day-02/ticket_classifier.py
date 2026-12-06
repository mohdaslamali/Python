import os
import json
import requests

URL = "https://api.groq.com/openai/v1/chat/completions"
HEADERS = {
    "Authorization": f"Bearer {os.environ['GROQ_API_KEY']}",
    "Content-Type": "application/json",
}
MODEL = "openai/gpt-oss-120b"
TEMPERATURE = 0.0

test_tickets = [
    {
        "id": 1,
        "text": "I was charged twice for my monthly subscription this morning. Please refund the extra amount.",
        "expected": "Billing",
    },
    {
        "id": 2,
        "text": "The mobile app crashes immediately every time I try to upload a PDF invoice.",
        "expected": "Technical",
    },
    {
        "id": 3,
        "text": "I forgot my password and the reset link is not arriving in my inbox.",
        "expected": "Account",
    },
    {
        "id": 4,
        "text": "Can you update my company GST number on last month's receipt?",
        "expected": "Billing",
    },
    {
        "id": 5,
        "text": "API requests are returning a 504 Gateway Timeout error since 10 AM.",
        "expected": "Technical",
    },
]

ZERO_SHOT_SYSTEM = (
    "You are a support-ticket classifier. Classify the user's ticket into exactly one "
    "of these categories: Billing, Technical, Account. Reply with ONLY the category name."
)

FEW_SHOT_SYSTEM = """You are a support-ticket classifier. Classify the user's ticket into exactly one of these categories: Billing, Technical, Account. Reply with ONLY the category name.

Examples:
Ticket: "My credit card payment failed during checkout."
Category: Billing

Ticket: "Dashboard charts are not loading on Chrome."
Category: Technical

Ticket: "How do I change the email address linked to my profile?"
Category: Account"""

JSON_SYSTEM = (
    "You are a support-ticket classifier. Classify the ticket into Billing, Technical, or Account. "
    'Respond ONLY with a valid JSON object matching this exact template: '
    '{"category": "<Billing|Technical|Account>", "confidence": "<high|medium|low>"}'
)

def call_groq(system_prompt: str, user_text: str) -> str:
    payload = {
        "model": MODEL,
        "temperature": TEMPERATURE,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_text},
        ],
    }
    response = requests.post(URL, headers=HEADERS, json=payload, timeout=60)
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"].strip()

print("=== 1. ZERO-SHOT EVALUATION ===")
zero_shot_score = 0
for t in test_tickets:
    pred = call_groq(ZERO_SHOT_SYSTEM, t["text"])
    is_correct = pred.lower() == t["expected"].lower()
    if is_correct:
        zero_shot_score += 1
    print(f"Ticket {t['id']}: Expected={t['expected']} | Predicted={pred} | Match={is_correct}")

print(f"\nZero-Shot Routing Score: {zero_shot_score}/5\n" + "-" * 50)

print("=== 2. FEW-SHOT EVALUATION ===")
few_shot_score = 0
for t in test_tickets:
    pred = call_groq(FEW_SHOT_SYSTEM, t["text"])
    is_correct = pred.lower() == t["expected"].lower()
    if is_correct:
        few_shot_score += 1
    print(f"Ticket {t['id']}: Expected={t['expected']} | Predicted={pred} | Match={is_correct}")

print(f"\nFew-Shot Routing Score: {few_shot_score}/5\n" + "-" * 50)

print("=== 3. JSON TEMPLATE EVALUATION ===")
valid_json_count = 0
for t in test_tickets:
    raw_output = call_groq(JSON_SYSTEM, t["text"])
    cleaned = raw_output.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    try:
        parsed = json.loads(cleaned)
        if "category" in parsed and "confidence" in parsed:
            valid_json_count += 1
            status = f"VALID JSON -> {parsed}"
        else:
            status = f"INVALID SCHEMA -> {raw_output}"
    except json.JSONDecodeError:
        status = f"INVALID JSON -> {raw_output}"
    print(f"Ticket {t['id']}: {status}")

print(f"\nValid JSON Score: {valid_json_count}/5")
