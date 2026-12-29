# Advent of 0G — Door VI: The Reindeer Stables

Agent: **Lentera**. Date: 29 Dec 2026.
Model: `0gm-2.0` via `https://router-api.0g.ai/v1`, campaign header
`X-0G-Source-Id: advent-of-0g` on every call.

## The tool

Lentera got one tool of its own, with function calling, that uses what
it remembers: **`lookup_memory(query)`** in `tool.py`. It searches
Lentera's saved memory files — `data/log.jsonl` (Door II chat log),
`data/recalls.jsonl` (Door IV recalls), and
`data/workbench-decisions.jsonl` (Door V decisions) — and returns the
best-matching dated records, so Lentera fetches a past decision instead
of guessing. The system prompt requires Lentera to call it before
answering anything about the past. The full run log is in
`data/tool-calls.jsonl`.

## Make it fetch — run 1 (29 Dec 2026, 07:09 WIB)

> you> Lentera, fetch from your memory: why did we choose a public GitHub
> repo for proof instead of posting on X, and why is your chat log
> JSONL? Quote the dates.

Lentera called the tool twice in one round:

- `lookup_memory({"query": "public GitHub repo for proof instead of posting on X Twitter"})`
  → 5 hits; top hit, workbench-decisions.jsonl: "Workbench decision,
  24 December: proof for every door goes in the public GitHub repo
  Flowjack94/advent-of-0g, one door-N.md file per door. We do not post
  on X, because the proof must be a public link anyone can open and
  check, and my X account stays out of it."
- `lookup_memory({"query": "chat log JSONL format"})`
  → 5 hits; top hit: "Workbench decision, 25 December: the Lentera chat
  CLI is Python standard library only, no dependencies, and the chat log
  is JSONL at data/log.jsonl because JSONL is append-only plain text
  that survives a crash mid-write and is easy to replay turn by turn."

Final answer quoted both decisions with their dates (24 and 25
December) and the reasons. Usage: prompt 1,515 + 2,727 tokens,
completion 132 + 233 tokens across the two calls.

## Make it fetch — run 2 (29 Dec 2026, 07:09 WIB)

> you> Lentera, fetch from your memory: what was my Christmas wish from
> Door I, and what is the most important thing to remember? Quote the
> dates.

Two more tool calls (`"Christmas wish Door I"`,
`"most important thing to remember"`), 5 hits each. Lentera fetched
the wish exactly — "a calm, focused week to build and grow my
channels" (saved 2026-12-26) — and the most-important-thing record
from 2026-12-25. Usage: prompt 1,509 + 3,142 tokens, completion
139 + 394 tokens.

Honest notes: the tool is a local keyword search over Lentera's own
saved files, executed by `tool.py` between the two model calls — the
model decides when to fetch and what to query, the tool does the
fetching. The API key stays in a secure vault and reaches the router
through a surrogate wrapper; it is never written to a file, env file,
or this repo.
