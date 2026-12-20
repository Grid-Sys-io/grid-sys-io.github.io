import os
import datetime
import re
import requests

# Set your topic here
TOPIC = "Tech tips, productivity, and digital tools"
API_KEY = os.environ.get("GEMINI_API_KEY")

today = datetime.date.today().strftime("%Y-%m-%d")
prompt = f"Write a helpful, SEO-friendly 500-word blog article about a unique sub-topic related to: {TOPIC}. Return the first line as the plain title (no markdown #), followed by a blank line, then the article body in Markdown."

url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={API_KEY}"
payload = {"contents": [{"parts": [{"text": prompt}]}]}

res = requests.post(url, json=payload, timeout=60)
res.raise_for_status()
text = res.json()["candidates"][0]["content"]["parts"][0]["text"].strip()

lines = text.splitlines()
title = lines[0].replace("#", "").strip()
body = "\n".join(lines[1:]).strip()

slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:60]
os.makedirs("_posts", exist_ok=True)
filename = f"_posts/{today}-{slug}.md"

content = f"""---
layout: default
title: "{title.replace('"', '')}"
date: {today}
---

# {title}

{body}
"""

with open(filename, "w", encoding="utf-8") as f:
    f.write(content)

print(f"Created {filename}")
