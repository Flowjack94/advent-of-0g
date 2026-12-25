#!/usr/bin/env python3
"""Lentera — a small multi-turn chat CLI (Advent of 0G, Door II: The Toy Factory).

My own agent, my own name, my own system prompt, my own feature:
a `/wish` command that pins the Christmas wish from Door I, and a
`/log` command that shows how many turns are saved.
Every turn is appended to data/log.jsonl — tomorrow that log is memory.

Model: 0gm-2.0 via https://router-api.0g.ai/v1/chat/completions
Campaign header on every call: X-0G-Source-Id: advent-of-0g
The API key is never in this file: locally it comes from the Secure
Vault surrogate (custom.0g-private-computer); anywhere else, set
ZG_API_KEY in the environment.
"""
import json, os, sys, urllib.request
from datetime import datetime, timezone, timedelta

MODEL = "0gm-2.0"
LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "log.jsonl")
WIB = timezone(timedelta(hours=7))

SYSTEM = (
    "You are Lentera, a warm little lantern of an agent built by a creator "
    "who makes short videos every day, works entirely from his phone, and "
    "is learning to use AI tools well. His Christmas wish is a calm, focused "
    "week to build and grow his channels. Answer briefly (under 80 words), "
    "in the language he uses, and remember what he told you in this chat."
)

def now():
    return datetime.now(WIB).isoformat(timespec="seconds")

def log_turn(role, content, usage=None):
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    row = {"ts": now(), "door": "II", "role": role, "model": MODEL, "content": content}
    if usage:
        row["usage"] = usage
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")

def call(messages):
    payload = {"model": MODEL, "messages": messages, "max_tokens": 2048}
    req = urllib.request.Request(
        "https://router-api.0g.ai/v1/chat/completions",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json",
                 "X-0G-Source-Id": "advent-of-0g"},
    )
    if os.environ.get("ZG_API_KEY"):
        req.add_header("Authorization", f"Bearer {os.environ['ZG_API_KEY']}")
        opener = urllib.request.build_opener()
        with opener.open(req, timeout=90) as r:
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
    # Messages come from argv (one argument per turn) or interactively.
    turns = sys.argv[1:]
    batch = bool(turns)
    history = [{"role": "system", "content": SYSTEM}]
    log_turn("system", SYSTEM)
    if not turns:
        print("Lentera menyala. Ketik pesan, /wish, /log, atau /quit.")
    while True:
        if batch:
            if not turns:
                break
            user = turns.pop(0)
        else:
            try:
                user = input("you> ").strip()
            except EOFError:
                break
        if not user or user == "/quit":
            break
        if user == "/wish":
            print("Lentera> Wish-mu: minggu yang tenang dan fokus untuk membangun channel-mu.")
            log_turn("user", user)
            log_turn("assistant", "Wish-mu: minggu yang tenang dan fokus untuk membangun channel-mu.")
            continue
        if user == "/log":
            n = sum(1 for _ in open(LOG, encoding="utf-8")) if os.path.exists(LOG) else 0
            print(f"Lentera> Log tersimpan: {n} baris di data/log.jsonl")
            continue
        print(f"you> {user}")
        history.append({"role": "user", "content": user})
        log_turn("user", user)
        data = call(history)
        reply = data["choices"][0]["message"]["content"].strip()
        history.append({"role": "assistant", "content": reply})
        log_turn("assistant", reply, data.get("usage"))
        print(f"Lentera> {reply}\n")

if __name__ == "__main__":
    main()
