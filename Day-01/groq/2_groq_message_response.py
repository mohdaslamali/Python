import os
from groq import Groq

client = Groq(api_key=os.environ["GROQ_API_KEY"])
resp = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {"role": "system", "content": "You are a concise senior Python developer."},
        {"role": "user", "content": "Give 3 tips for writing clean Python code."}
    ]
)
print(resp.choices[0].message.content)
