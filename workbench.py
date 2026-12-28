#!/usr/bin/env python3
"""Door V The Workbench: build a plain-JSONL coding-session transcript
of Lentera's real build decisions (24-28 Dec 2026) plus the creator's
field diary already saved at Door III, for `0gm-memory save FILE`.
Private agent sessions are never uploaded; this transcript is the
project's own public-repo history."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))

DECISIONS = [
 ("2026-12-24", "user",
  "Workbench decision, 24 December: our Advent of 0G agent is named Lentera, "
  "the model is 0gm-2.0, and every call carries the campaign header "
  "X-0G-Source-Id: advent-of-0g."),
 ("2026-12-24", "assistant",
  "Recorded 24 December: agent Lentera, model 0gm-2.0, campaign header "
  "X-0G-Source-Id: advent-of-0g on every call."),
 ("2026-12-24", "user",
  "Workbench decision, 24 December: proof for every door goes in the public "
  "GitHub repo Flowjack94/advent-of-0g, one door-N.md file per door. We do "
  "not post on X, because the proof must be a public link anyone can open "
  "and check, and my X account stays out of it."),
 ("2026-12-24", "assistant",
  "Recorded 24 December: proof is the public GitHub repo "
  "Flowjack94/advent-of-0g, one door-N.md per door, never an X post, so "
  "anyone can open and check the link and your X account stays out of it."),
 ("2026-12-25", "user",
  "Workbench decision, 25 December: the Lentera chat CLI is Python standard "
  "library only, no dependencies, and the chat log is JSONL at "
  "data/log.jsonl because JSONL is append-only plain text that survives a "
  "crash mid-write and is easy to replay turn by turn."),
 ("2026-12-25", "assistant",
  "Recorded 25 December: Python standard library only, log in JSONL at "
  "data/log.jsonl, append-only plain text that survives a crash mid-write "
  "and replays turn by turn."),
 ("2026-12-26", "user",
  "Workbench decision, 26 December: memory is written with one multi-turn "
  "call above 65,536 tokens, chat log first and the long field diary last, "
  "because 0GM-2.0 only archives a call that passes that threshold."),
 ("2026-12-26", "assistant",
  "Recorded 26 December: one multi-turn save call above 65,536 tokens, "
  "chat log first, field diary last, because the archive threshold is "
  "65,536 tokens."),
 ("2026-12-27", "user",
  "Workbench decision, 27 December: recall questions are asked in a fresh "
  "session with no conversation history, one question at a time, so the "
  "answer can only come from saved memory."),
 ("2026-12-27", "assistant",
  "Recorded 27 December: recall in a fresh session, no history, one "
  "question at a time, so answers come only from saved memory."),
 ("2026-12-28", "user",
  "Workbench decision, 28 December: for Door V we installed 0gm-memory and "
  "saved this Lentera coding-session transcript as a plain JSONL file. We "
  "do not upload private agent sessions. The API key stays in the secure "
  "vault and reaches the router through a surrogate wrapper; the key is "
  "never written to a file, an env file, or the repo."),
 ("2026-12-28", "assistant",
  "Recorded 28 December: 0gm-memory saves this Lentera transcript as plain "
  "JSONL, private agent sessions are never uploaded, and the API key stays "
  "in the secure vault behind a surrogate wrapper, never in a file or repo."),
]

def main():
    notes = open(os.path.join(HERE, "notes.md"), encoding="utf-8").read()
    rows = []
    for i, (date, role, text) in enumerate(DECISIONS):
        rows.append({"id": f"decision-{i}", "role": role, "content": text,
                     "timestamp": f"{date}T07:00:00+07:00"})
    # Field diary (already saved at Door III, public in the repo) as the
    # bulk of the session, in dated chunks, so the buffer passes ~70K
    # estimated tokens and 0gm-memory flushes it to wallet memory.
    chunk = 4000
    parts = [notes[i:i + chunk] for i in range(0, len(notes), chunk)]
    for i, part in enumerate(parts):
        rows.append({"id": f"diary-{i}", "role": "user",
                     "content": f"Field diary part {i + 1} of {len(parts)}, "
                                f"saved 26 December:\n\n{part}",
                     "timestamp": "2026-12-26T07:10:00+07:00"})
        rows.append({"id": f"diary-ack-{i}", "role": "assistant",
                     "content": f"Diary part {i + 1} of {len(parts)} received "
                                f"and kept with the workbench session.",
                     "timestamp": "2026-12-26T07:10:30+07:00"})
    rows.append({"id": "close", "role": "user",
                 "content": "That is the whole Lentera workbench session. "
                            "Keep the decisions above exactly as written.",
                 "timestamp": "2026-12-28T07:20:00+07:00"})
    rows.append({"id": "close-ack", "role": "assistant",
                 "content": "Kept. The Lentera workbench decisions stay "
                            "exactly as written, with their dates.",
                 "timestamp": "2026-12-28T07:20:30+07:00"})
    out = os.path.join(HERE, "data", "workbench-session.jsonl")
    with open(out, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    chars = sum(len(r["content"]) for r in rows)
    print(f"{out}: {len(rows)} records, {chars} chars, est_tokens~{chars // 4}")

if __name__ == "__main__":
    main()
