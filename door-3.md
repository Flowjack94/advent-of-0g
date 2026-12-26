# Advent of 0G — Door III: The Library

Agent: **Lentera**. Date: 26 Dec 2026.
Model: `0gm-2.0` via `https://router-api.0g.ai/v1/chat/completions`,
campaign header `X-0G-Source-Id: advent-of-0g`.

## What I saved

One multi-turn call over 65,536 tokens (`save.py` in this repo):
my whole chat log from Doors I–II (16 user/assistant turns) plus my own
long document, `notes.md` — "Lentera's Library", a 294-entry creator's
field diary (340,035 bytes) about building short videos from a phone,
the Christmas wish (a calm, focused week to build and grow my channels),
and the method: one clear object, one honest title, one fair twist,
one kind question. The save is recorded in `data/saves.jsonl`.

## Result (real usage from the API)

```json
{"prompt_tokens": 78257, "completion_tokens": 837,
 "memory_write_tokens": 1258, "total_tokens": 79094}
```

78,257 prompt tokens — over the 65,536 line — and 1,258 memory-write
tokens: the book was written to memory, not just read.

## Lentera's reply

> Lentera here. I have saved your chat log and the long document to memory. Your Christmas wish is a calm, focused week to build and grow your channels. I also remember your three personal facts: you make short videos every day, work entirely from your phone, and are learning to use AI tools well. The method from the diary is: one clear object, one honest title, one fair twist, one kind question.
