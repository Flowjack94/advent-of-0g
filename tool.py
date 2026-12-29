#!/usr/bin/env python3
"""Lentera's first tool (Advent of 0G, Door VI: The Reindeer Stables).

One tool of its own, with function calling, that uses what it remembers:
`lookup_memory(query)` searches Lentera's saved memory files
(data/log.jsonl from Door II, data/recalls.jsonl from Door IV,
data/workbench-decisions.jsonl from Door V) and returns the matching
dated lines, so Lentera can fetch a past decision instead of guessing.

Model: 0gm-2.0 via https://router-api.0g.ai/v1/chat/completions
Campaign header on every call: X-0G-Source-Id: advent-of-0g
The API key is never in this file: locally it comes from the Secure
Vault surrogate (custom.0g-private-computer); anywhere else, set
ZG_API_KEY in the environment.
"""
import json, os, re, sys, urllib.request
from datetime import datetime, timezone, timedelta

MODEL = "0gm-2.0"
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
MEMORY_FILES = ["log.jsonl", "recalls.jsonl", "workbench-decisions.jsonl"]
TOOL_LOG = os.path.join(DATA, "tool-calls.jsonl")
WIB = timezone(timedelta(hours=7))

SYSTEM = (
    "You are Lentera, a warm little lantern of an agent. You have one tool, "
    "lookup_memory, which searches your saved memory files. Whenever you are "
    "asked about a past decision, wish, or anything you saved before, you "
    "MUST call lookup_memory first and answer only from what it returns, "
    "quoting the date. Never guess a past decision from your own knowledge."
)

TOOLS = [{
    "type": "function",
    "function": {
        "name": "lookup_memory",
        "description": (
            "Search Lentera's saved memory (chat log, recalls, and workbench "
            "decisions) for lines matching a query, and return the best "
            "matching dated records. Use this to fetch what was decided or "
            "saved before instead of guessing."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Keywords to search memory for, e.g. 'proof GitHub repo X' or 'chat log JSONL format'.",
                }
            },
            "required": ["query"],
        },
    },
}]


def now():
    return datetime.now(WIB).isoformat(timespec="seconds")


def lookup_memory(query):
    """The tool itself: keyword search over Lentera's saved memory files."""
    words = [w for w in re.findall(r"[a-z0-9]+", query.lower()) if len(w) > 2]
    scored = []
    for name in MEMORY_FILES:
        path = os.path.join(DATA, name)
        if not os.path.exists(path):
            continue
        for line in open(path, encoding="utf-8"):
            line = line.strip()
            if not line:
                continue
            low = line.lower()
            score = sum(low.count(w) for w in words)
            if score:
                scored.append((score, name, line))
    scored.sort(key=lambda x: -x[0])
    hits = []
    for score, name, line in scored[:5]:
        try:
            row = json.loads(line)
            text = row.get("content") or row.get("text") or line
            ts = row.get("ts") or row.get("date") or ""
        except json.JSONDecodeError:
            text, ts = line, ""
        hits.append({"file": name, "ts": ts, "score": score, "text": str(text)[:600]})
    return {"query": query, "hits": hits}


def call(messages):
    payload = {"model": MODEL, "messages": messages, "tools": TOOLS,
               "tool_choice": "auto", "max_tokens": 2048}
    req = urllib.request.Request(
        "https://router-api.0g.ai/v1/chat/completions",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json",
                 "X-0G-Source-Id": "advent-of-0g"},
    )
    if os.environ.get("ZG_API_KEY"):
        req.add_header("Authorization", f"Bearer {os.environ['ZG_API_KEY']}")
        with urllib.request.build_opener().open(req, timeout=90) as r:
            return json.loads(r.read().decode())
    sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
    from dynamic_credentials import add_surrogate_to_request, read_json_response
    add_surrogate_to_request(req, "custom.0g-private-computer",
                             allowed_hosts=["router-api.0g.ai"])

    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a):
            raise RuntimeError("redirect refused")

    with urllib.request.build_opener(NoRedirect()).open(req, timeout=90) as r:
        return read_json_response(r)


def main():
    question = " ".join(sys.argv[1:]) or (
        "Lentera, fetch from your memory: why did we choose a public GitHub "
        "repo for proof instead of posting on X, and why is your chat log "
        "JSONL? Quote the dates."
    )
    messages = [{"role": "system", "content": SYSTEM},
                {"role": "user", "content": question}]
    print(f"you> {question}")
    record = {"ts": now(), "door": "VI", "model": MODEL,
              "question": question, "tool_calls": [], "usage": []}
    for round_no in range(1, 4):
        data = call(messages)
        if data.get("usage"):
            record["usage"].append(data["usage"])
        msg = data["choices"][0]["message"]
        tool_calls = msg.get("tool_calls") or []
        if not tool_calls:
            answer = (msg.get("content") or "").strip()
            print(f"Lentera> {answer}")
            record["answer"] = answer
            break
        messages.append(msg)
        for tc in tool_calls:
            fn = tc["function"]["name"]
            args = json.loads(tc["function"].get("arguments") or "{}")
            print(f"[tool call round {round_no}] {fn}({json.dumps(args, ensure_ascii=False)})")
            if fn != "lookup_memory":
                result = {"error": f"unknown tool {fn}"}
            else:
                result = lookup_memory(args.get("query", ""))
            print(f"[tool result] {len(result.get('hits', []))} hit(s):")
            for hit in result.get("hits", []):
                print(f"  - {hit['file']} {hit['ts']} (score {hit['score']}): {hit['text'][:160]}")
            record["tool_calls"].append({"name": fn, "arguments": args, "result": result})
            messages.append({"role": "tool", "tool_call_id": tc["id"],
                             "content": json.dumps(result, ensure_ascii=False)})
    else:
        record["answer"] = None
        print("Lentera> (no final answer after 3 tool rounds)")
    os.makedirs(DATA, exist_ok=True)
    with open(TOOL_LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")
    print(f"[saved] {TOOL_LOG}")
    if not record["tool_calls"] or not record.get("answer"):
        sys.exit(1)


if __name__ == "__main__":
    main()
