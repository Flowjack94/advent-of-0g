#!/usr/bin/env python3
"""Lentera Door III (The Library): save chat log + long document to memory.

One multi-turn call to 0gm-2.0 over 65,536 tokens: every saved chat turn
from ../chat-log.jsonl, then notes.md as the final user turn.
Campaign header X-0G-Source-Id: advent-of-0g on the call.
Each save is recorded in data/saves.jsonl. Key never in this file:
locally the Secure Vault surrogate, elsewhere ZG_API_KEY env.
"""
import json, os, sys, urllib.request
from datetime import datetime, timezone, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL = "0gm-2.0"
WIB = timezone(timedelta(hours=7))

def main():
    notes = open(os.path.join(HERE, "notes.md"), encoding="utf-8").read()
    turns = []
    with open(os.path.join(HERE, "..", "chat-log.jsonl"), encoding="utf-8") as f:
        for line in f:
            row = json.loads(line)
            if row["role"] in ("user", "assistant"):
                turns.append({"role": row["role"], "content": row["content"]})
    messages = [{"role": "system", "content":
        "You are Lentera, a warm little lantern of an agent. Remember what "
        "your creator told you and the long document he saves with you."}]
    messages += turns
    messages.append({"role": "user", "content":
        "Lentera, this is Door III, The Library. Save this book to your memory: "
        "my chat log above, plus my long document below. When you have it, reply "
        "in under 80 words: confirm the save, repeat my Christmas wish, and name "
        "the method from the diary (one clear object, one honest title, one fair "
        "twist, one kind question).\n\n" + notes})
    chars = sum(len(m["content"]) for m in messages)
    print(f"messages={len(messages)} chars={chars} est_tokens~{chars//4}")
    payload = {"model": MODEL, "messages": messages, "max_tokens": 2048}
    req = urllib.request.Request(
        "https://router-api.0g.ai/v1/chat/completions",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json",
                 "X-0G-Source-Id": "advent-of-0g"})
    if os.environ.get("ZG_API_KEY"):
        req.add_header("Authorization", f"Bearer {os.environ['ZG_API_KEY']}")
        opener = urllib.request.build_opener()
        with opener.open(req, timeout=300) as r:
            data = json.loads(r.read().decode())
    else:
        sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
        from dynamic_credentials import add_surrogate_to_request, read_json_response
        add_surrogate_to_request(req, "custom.0g-private-computer",
                                 allowed_hosts=["router-api.0g.ai"])
        class NoRedirect(urllib.request.HTTPRedirectHandler):
            def redirect_request(self, *a):
                raise RuntimeError("redirect refused")
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=300) as r:
            data = read_json_response(r)
    reply = data["choices"][0]["message"]["content"].strip()
    usage = data.get("usage", {})
    print("usage:", json.dumps(usage))
    print("Lentera>", reply)
    os.makedirs(os.path.join(HERE, "data"), exist_ok=True)
    rec = {"ts": datetime.now(WIB).isoformat(timespec="seconds"), "door": "III",
           "model": MODEL, "messages": len(messages), "chars": chars,
           "usage": usage, "reply": reply}
    with open(os.path.join(HERE, "data", "saves.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    with open(os.path.join(HERE, "..", "door3-response.json"), "w", encoding="utf-8") as f:
        json.dump({"usage": usage, "reply": reply,
                   "trace": data.get("x_0g_trace")}, f, ensure_ascii=False, indent=1)

if __name__ == "__main__":
    main()
