# Advent of 0G — Door VII: The Sleigh Launch

Agent: **Lentera**. Date: 30 Dec 2026.
Model: `0gm-2.0` via `https://router-api.0g.ai/v1`, campaign header
`X-0G-Source-Id: advent-of-0g` on the call.

## Ship it

Everything built this week is aboard and public in this repo:
`chat.py` (Door II chat CLI), `save.py` + `notes.md` (Door III Library
save), `ask.py` (Door IV fresh-session recall), `workbench.py`
(Door V 0gm-memory save), `tool.py` (Door VI `lookup_memory` tool),
and `data/` (chat log, saves, recalls, tool calls, decisions).
One proof file per door: `door-1.md` … `door-7.md`.

## Ask again — the Door IV question, one last time

Asked 30 Dec 2026, fresh call, no conversation history:

> What was my Christmas wish? Quote my words exactly and give the
> date it was saved.

Lentera answered:

> Hello! Your Christmas wish was:
>
> *"My Christmas wish is a calm, focused week to build and grow my
> channels."*
>
> It was saved on **26 December 2026**.
>
> I've held onto this wish closely—it's the quiet foundation of
> everything we build together. May your week stay steady,
> productive, and full of creative momentum. 🌙

Usage: prompt 10,149 tokens (1,925 cached), completion 248,
memory-extension 2,459, total 10,397.

The wish from the Door I letter came back word for word, with the
date it was saved (26 Dec 2026, the Door III Library save) — the
Memory Card for this door carries this same question, answer, and
date.

Honest notes: proof is this public repo, not an X post. The API key
stays in a secure vault and reaches the router through a surrogate
wrapper; it is never written to a file, env file, or this repo.
