import os
from groq import Groq

client = Groq(api_key=os.environ["GROQ_API_KEY"])
messages = []

for msg in ["Hi, I am learning Python and Groq API.", "What two topics did I just mention?"]:
    messages.append({"role": "user", "content": msg})
    resp = client.chat.completions.create(model="openai/gpt-oss-120b", messages=messages)
    reply = resp.choices[0].message.content
    messages.append({"role": "assistant", "content": reply})
    print("User:", msg)
    print("Assistant:", reply, "\n")
