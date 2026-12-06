# Day 2 Assignment: Support-Ticket Classifier Submission

## 1. Test Tickets & Ground-Truth Labels
Categories: `Billing`, `Technical`, `Account`

1. **"I was charged twice for my monthly subscription this morning. Please refund the extra amount."** -> `Billing`
2. **"The mobile app crashes immediately every time I try to upload a PDF invoice."** -> `Technical`
3. **"I forgot my password and the reset link is not arriving in my inbox."** -> `Account`
4. **"Can you update my company GST number on last month's receipt?"** -> `Billing`
5. **"API requests are returning a 504 Gateway Timeout error since 10 AM."** -> `Technical`

---

## 2. Prompts Used (Fixed Model: `openai/gpt-oss-120b`, Temperature: `0.0`)

### Zero-Shot Prompt
> You are a support-ticket classifier. Classify the user's ticket into exactly one of these categories: Billing, Technical, Account. Reply with ONLY the category name.

### Few-Shot Prompt
> You are a support-ticket classifier. Classify the user's ticket into exactly one of these categories: Billing, Technical, Account. Reply with ONLY the category name.
>
> Examples:
> Ticket: "My credit card payment failed during checkout." -> Category: Billing
> Ticket: "Dashboard charts are not loading on Chrome." -> Category: Technical
> Ticket: "How do I change the email address linked to my profile?" -> Category: Account

### JSON Template Prompt
> You are a support-ticket classifier. Classify the ticket into Billing, Technical, or Account. Respond ONLY with a valid JSON object matching this exact template: `{"category": "<Billing|Technical|Account>", "confidence": "<high|medium|low>"}`

---

## 3. Evaluation Scores
* **Zero-Shot Routing Score:** 5/5
* **Few-Shot Routing Score:** 5/5
* **JSON Template Score:** 5/5

---

## 4. One Limitation
* **Category Overlap / Ambiguity:** Real-world tickets often span multiple categories (for example, *"I was billed twice because the checkout API threw a timeout error"* involves both `Billing` and `Technical`), forcing a single-label classifier to guess one primary category instead of capturing secondary issues.
