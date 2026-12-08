"""Local demo server. Run: python server.py  ->  http://127.0.0.1:8765"""
import json
import re
import uuid
from datetime import datetime
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pipeline

APP = Path(__file__).resolve().parent
EMAILS = APP / "emails.json"
SIMULATED = pipeline.DATA / "simulated.json"
PORT = 8765


def load(path, fallback):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else fallback


def inbox():
    items = []
    for email in load(SIMULATED, []) + load(EMAILS, []):
        items.append({**email, "result": load(pipeline.DATA / f"{email['id']}.json", None)})
    return items


def catalog_index():
    """Rule and service IDs -> catalog text, so the UI can show why a rule applies."""
    text = pipeline.CATALOG.read_text(encoding="utf-8")
    index = {}
    for row in re.finditer(r"^\| ([RKF]\d{1,2}) \| (.+) \|$", text, re.M):
        index[row.group(1)] = " | ".join(part.strip().replace("**", "") for part in row.group(2).split("|"))
    for card in re.finditer(r"^### (.+)\n((?:(?!^### |^## ).*\n)+)", text, re.M):
        title, body = card.group(1), card.group(2).strip().replace("**", "")
        for key in re.findall(r"\b([ECDMX]\d)\b|^(\d\.\d)", title):
            index[key[0] or key[1]] = f"{title}\n{body}"
    return index


def sources():
    result = {}
    for path in pipeline.SOURCES.glob("S*.md"):
        text = path.read_text(encoding="utf-8")
        result[path.stem] = {"title": text.splitlines()[0].lstrip("# "), "text": text,
                             "url": (re.search(r"^URL: (\S+)", text, re.M) or [None, ""])[1]}
    return result


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(APP / "static"), **kwargs)

    def send_json(self, data, status=200):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def local_request(self):
        # Blocks other websites in the same browser from using this server (and your model quota).
        return self.headers.get("Host") in (f"127.0.0.1:{PORT}", f"localhost:{PORT}")

    def do_GET(self):
        if not self.local_request():
            return self.send_json({"error": "forbidden"}, 403)
        if self.path == "/api/state":
            final = APP.parent / "task2" / "2b-reply-to-send.md"
            return self.send_json({
                "emails": inbox(), "catalog": catalog_index(), "sources": sources(),
                "final": {"kestrel": pipeline.parse_draft(final.read_text(encoding="utf-8"))} if final.exists() else {},
            })
        return super().do_GET()

    def do_POST(self):
        if not self.local_request() or self.headers.get("Content-Type") != "application/json":
            return self.send_json({"error": "forbidden"}, 403)
        if self.path != "/api/incoming":
            return self.send_json({"error": "not found"}, 404)
        length = int(self.headers.get("Content-Length", 0))
        if not 0 < length < 40_000:
            return self.send_json({"error": "Email is empty or too long."}, 400)
        try:
            data = json.loads(self.rfile.read(length))
            body = data["body"].strip()
            if not body:
                return self.send_json({"error": "Email is empty."}, 400)
            email = {"id": "sim-" + uuid.uuid4().hex[:8], "from": data.get("from", "").strip() or "Unknown sender",
                     "company": "Simulated", "subject": data.get("subject", "").strip() or body.splitlines()[0][:60],
                     "time": datetime.now().strftime("%H:%M"), "body": body}
            result = pipeline.process(email["id"], f"From: {email['from']}\n\n{body}")
            pipeline.DATA.mkdir(exist_ok=True)
            SIMULATED.write_text(json.dumps([email] + load(SIMULATED, []), ensure_ascii=False, indent=1), encoding="utf-8")
            return self.send_json({**email, "result": result})
        except Exception as error:
            return self.send_json({"error": str(error)}, 500)


if __name__ == "__main__":
    print(f"PS Inbox: http://127.0.0.1:{PORT}")
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
