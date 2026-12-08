"""Draft and audit all sample emails once, so the demo opens instantly.

Existing runs in ps-first-response/runs are reused unchanged (Kestrel = the Task 2a response).
Use --force to rebuild drafts that already exist in data/.
"""
import json
import sys
from concurrent.futures import ThreadPoolExecutor

import pipeline

DATE = "2026-12-08"


def build(email):
    target = pipeline.DATA / f"{email['id']}.json"
    if target.exists() and "--force" not in sys.argv:
        return
    run = pipeline.SKILL_DIR / "runs" / f"{email['id']}.md"
    raw = run.read_text(encoding="utf-8").strip() if run.exists() else None
    text = email["body"] if email["id"] == "kestrel" else f"From: {email['from']}\n\n{email['body']}"
    try:
        meta = pipeline.process(email["id"], text, raw_draft=raw, today=DATE)["meta"]
        print(email["id"], meta["claims"], flush=True)
    except Exception as error:
        print(email["id"], "FAILED:", error, flush=True)


if __name__ == "__main__":
    emails = json.loads((pipeline.APP / "emails.json").read_text(encoding="utf-8"))
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(build, emails))
