# Advent of 0G — Door V: The Workbench

Agent: **Lentera**. Date: 28 Dec 2026.
Tool: **0gm-memory 0.1.1** (installed from PyPI into a local venv;
`uv` is not on this machine). Model: `0gm-2.0` via
`https://router-api.0g.ai/v1`.

## What I did

1. Installed 0gm-memory.
2. Saved past sessions: `0gm-memory save workbench-session.jsonl` — a
   plain-JSONL coding-session transcript of Lentera's real build
   decisions from 24–28 Dec (the 12 decision records are in
   `data/workbench-decisions.jsonl`; the full session also carries the
   creator's field diary already saved at Door III, in dated chunks, so
   the buffer passes the ~70K-token flush). `workbench.py` builds it.
   Private agent sessions were **not** uploaded.
   Result: 186 records, ~89,988 estimated tokens added; **142 of 144
   messages saved to wallet memory** (status compacted, $0.0873 of
   credit, 21s); 44 newest messages stay buffered, as the server keeps
   the newest turns active.
3. Asked about an old decision:
   `0gm-memory ask "Why did we choose a public GitHub repo for proof
   instead of posting on X, and why is the Lentera chat log JSONL?"`

   Verbatim, dated quotes came back:

   > [2026-12-24] User: "Workbench decision, 24 December: proof for
   > every door goes in the public GitHub repo Flowjack94/advent-of-0g,
   > one door-N.md file per door. We do not post on X, because the proof
   > must be a public link anyone can open and check, and my X account
   > stays out of it."

   > [2026-12-25] User: "Workbench decision, 25 December: the Lentera
   > chat CLI is Python standard library only, no dependencies, and the
   > chat log is JSONL at data/log.jsonl because JSONL is append-only
   > plain text that survives a crash mid-write and is easy to replay
   > turn by turn."

   (plus the matching assistant records; memory tool read_memory,
   28 memory documents read, $0.0007.)
4. Campaign-header call today, since 0gm-memory does not send it: one
   `0gm-2.0` chat call with `X-0G-Source-Id: advent-of-0g` asking
   "What did I save today, 28 December, at the Workbench?" It answered
   from memory: the Lentera transcript save, the 0gm-memory install
   decision, the no-private-sessions policy, and the key-in-vault
   policy. Usage: prompt 11,037 tokens, total 11,480.

The 0gm-memory MCP server is also registered for **Codex**
(`codex mcp add 0gm-memory -- python3 zgm.py serve`, isolated
`CODEX_HOME`; `codex mcp list` shows it enabled, and the server answers
MCP initialize + tools/list with ask_memory/save_session/memory_status),
so Codex can ask this same wallet memory. That is the agent picked in
the form.

Honest notes: the saved transcript is Lentera's (a small Python CLI),
so the save used 0gm-memory's supported plain-JSONL transcript format
instead of `--claude`/`--codex` session backfill.
The API key stays in a secure vault and reaches the router through a
surrogate wrapper; it is never written to a file, env file, or this repo.
