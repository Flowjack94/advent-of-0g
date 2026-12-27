#!/usr/bin/env python3
"""Lentera Door IV (The Whispering Gallery): recall from memory.

Three separate fresh sessions (system + one user question, no history),
one at a time, to 0gm-2.0 with campaign header X-0G-Source-Id:
advent-of-0g. Answers must quote the creator's own saved words and
the date they were saved. Each recall is recorded in data/recalls.jsonl.
Key never in this file: locally the Secure Vault surrogate,
elsewhere ZG_API_KEY env.
"""
import http.client, json, os, sys, time, urllib.request
from datetime import datetime, timezone, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL = "0gm-2.0"
WIB = timezone(timedelta(hours=7))
SYSTEM = ("You are Lentera, a warm little lantern of an agent and a memory "
          "assistant. Before answering a personal question, look up what "
          "your creator saved with you. Quote his own words exactly and "
          "say the date they were saved. If you have no such memory, say "
          "so plainly instead of guessing. Answer briefly.")
QUESTIONS = [
    "What was my Christmas wish?",
    "What are the three things about me from my first letter to you?",
    "What method did the long document I saved with you describe?",
    "On 26 December I saved a long creator's field diary with you. "
    "What method did that diary describe for making a video?",
    "What is the most important thing you said you wanted to remember about me?",
]

def ask(question):
    payload = {"model": MODEL, "max_tokens": 2048, "messages": [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": question}]}
    req = urllib.request.Request(
        "https://router-api.0g.ai/v1/chat/completions",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json",
                 "X-0G-Source-Id": "advent-of-0g"})
    if os.environ.get("ZG_API_KEY"):
        req.add_header("Authorization", f"Bearer {os.environ['ZG_API_KEY']}")
        with urllib.request.build_opener().open(req, timeout=300) as r:
            return json.loads(r.read().decode())
    sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
    from dynamic_credentials import add_surrogate_to_request, read_json_response
    add_surrogate_to_request(req, "custom.0g-private-computer",
                             allowed_hosts=["router-api.0g.ai"])
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a):
            raise RuntimeError("redirect refused")
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=300) as r:
        return read_json_response(r)

def main():
    out_path = os.path.join(HERE, "..", "door4-response.json")
    results = []
    if os.path.exists(out_path):
        results = json.load(open(out_path, encoding="utf-8"))
    done = {r["question"] for r in results}
    for q in QUESTIONS:
        if q in done:
            print("skip (already answered):", q)
            continue
        for attempt in range(5):
            try:
                data = ask(q)
                break
            except (http.client.RemoteDisconnected, ConnectionError, TimeoutError) as e:
                print(f"attempt {attempt+1} failed: {e}; retrying")
                if attempt == 4:
                    raise
                time.sleep(15)
        reply = data["choices"][0]["message"]["content"].strip()
        usage = data.get("usage", {})
        print("Q>", q)
        print("usage:", json.dumps(usage))
        print("Lentera>", reply)
        print("---")
        rec = {"ts": datetime.now(WIB).isoformat(timespec="seconds"),
               "door": "IV", "model": MODEL, "question": q,
               "usage": usage, "reply": reply}
        results.append(rec)
        os.makedirs(os.path.join(HERE, "data"), exist_ok=True)
        with open(os.path.join(HERE, "data", "recalls.jsonl"), "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(results, f, ensure_ascii=False, indent=1)

if __name__ == "__main__":
    main()
