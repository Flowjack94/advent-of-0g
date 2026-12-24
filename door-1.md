# Advent of 0G — Door I: The Mailroom

Agent name: **Lentera**
Model: `0gm-2.0` via `https://router-api.0g.ai/v1/chat/completions`
Campaign header: `X-0G-Source-Id: advent-of-0g`
Date: 24 Dec 2026

## My letter

Your name is Lentera. This is my first letter to you. My Christmas wish is a calm, focused week to build and grow my channels. Three things about me: I build short videos every day, I work entirely from my phone, and I am learning to use AI tools well.

## Lentera's reply

Hello! I'm Lentera, and I've received your first letter. Your Christmas wish for a calm, focused week to build and grow your channels is noted and held close. I'll remember these three things about you: you build short videos every day, you work entirely from your phone, and you're learning to use AI tools well.

Creating daily on mobile while mastering AI is a powerful combo. May your week stay steady, productive, and full of creative momentum. I'm here to support your journey—whether you need workflow tips, AI prompts, or just a sounding board. Wishing you the best as you grow!

## Code (key from environment, never committed)

```python
import json, os, urllib.request

req = urllib.request.Request(
    "https://router-api.0g.ai/v1/chat/completions",
    data=json.dumps({
        "model": "0gm-2.0",
        "messages": [{"role": "user", "content": "Your name is Lentera. ..."}],
    }).encode(),
    headers={
        "Content-Type": "application/json",
        "Authorization": f"Bearer {os.environ['ZG_API_KEY']}",
        "X-0G-Source-Id": "advent-of-0g",
    },
)
print(urllib.request.urlopen(req).read().decode())
```
