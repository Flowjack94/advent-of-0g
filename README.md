# Advent of 0G

Proof of work for the Advent of 0G doors. Agent: Lentera — a small
agent that remembers: my Christmas wish, three things about me, a
creator's field diary, and every build decision from the week.

- [Door I — The Mailroom](door-1.md)
- [Door II — The Toy Factory](door-2.md)
- [Door III — The Library](door-3.md)
- [Door IV — The Whispering Gallery](door-4.md)
- [Door V — The Workbench](door-5.md)
- [Door VI — The Reindeer Stables](door-6.md)
- [Door VII — The Sleigh Launch](door-7.md)

Code: `chat.py` (chat CLI), `save.py` (memory save), `ask.py`
(fresh-session recall), `workbench.py` (0gm-memory save), `tool.py`
(`lookup_memory` function-calling tool). Logs in `data/`.
Model `0gm-2.0` via `https://router-api.0g.ai/v1` with header
`X-0G-Source-Id: advent-of-0g`. The API key is never in this repo.
