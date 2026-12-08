"""Save a text snapshot of every public source the catalog cites (references/sources/S*.md)."""
import io
import re
import urllib.request
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "ps-first-response" / "references" / "sources"

SOURCES = {
    "S1": ("PS landing page", ["https://lp.jetbrains.com/ps/"]),
    "S2": ("PS service menu and IDE Services page", ["https://lp.jetbrains.com/ps/menu/", "https://lp.jetbrains.com/ps/menu/ps-con-ides/"]),
    "S3": ("PS Access Pass", ["https://lp.jetbrains.com/ps-access-pass/"]),
    "S4": ("Workshop pages", ["https://lp.jetbrains.com/ps-edu-idea/", "https://lp.jetbrains.com/ps-edu-ai/"]),
    "S5": ("PS Terms and Conditions", ["https://www.jetbrains.com/legal/docs/terms/professional-services/"]),
    "S6": ("Service description PS-EDU-IDEA", ["https://resources.jetbrains.com/storage/products/professional-services/PS-EDU-IDEA.pdf"]),
    "S7": ("Service description PS-EDU-AI", ["https://resources.jetbrains.com/storage/products/professional-services/PS-EDU-AI.pdf"]),
    "S8": ("TeamCity Deployment and Migration", ["https://lp.jetbrains.com/ps/menu/ps-dep-tc/"]),
    "S9": ("Custom Plugin Development", ["https://lp.jetbrains.com/ps-dev-plugin/"]),
    "S10": ("AI Agents Development", ["https://lp.jetbrains.com/ps-dev-ai-agents"]),
    "S11": ("Kotlin Multiplatform Consulting", ["https://lp.jetbrains.com/ps-con-kmp/"]),
    "S12": ("Startup discount program", ["https://www.jetbrains.com/store/startups/"]),
    "S13": ("AI Enterprise in isolated infrastructure", ["https://www.jetbrains.com/help/ide-services/aie-on-premises.html"]),
    "S14": ("Jenkins to TeamCity migration guidelines", ["https://www.jetbrains.com/help/teamcity/jenkins-to-teamcity-migration-guidelines.html"]),
    "S15": ("TeamCity On-Premises to Cloud migration", ["https://www.jetbrains.com/help/teamcity/cloud/migrate-from-teamcity-on-premises-to-teamcity-cloud.html"]),
    "S16": ("MPS Consulting", ["https://lp.jetbrains.com/ps-con-mps"]),
}

BLOCK = {"p", "div", "li", "h1", "h2", "h3", "h4", "h5", "tr", "br", "section", "ul", "ol", "table"}
SKIP = {"script", "style", "noscript", "svg", "template"}


class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.skip += 1
        elif tag in BLOCK:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in SKIP and self.skip:
            self.skip -= 1
        elif tag in BLOCK:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def to_text(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (source snapshot)"})
    raw = urllib.request.urlopen(req, timeout=40).read()
    if url.endswith(".pdf"):
        from pypdf import PdfReader
        text = "\n".join(page.extract_text() or "" for page in PdfReader(io.BytesIO(raw)).pages)
    else:
        parser = Text()
        parser.feed(raw.decode("utf-8", "replace"))
        text = "".join(parser.parts)
    lines = [re.sub(r"[ \t\xa0]+", " ", line).strip() for line in text.splitlines()]
    return "\n".join(line for line in lines if line)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for sid, (title, urls) in SOURCES.items():
        blocks = []
        for url in urls:
            try:
                blocks.append(f"URL: {url}\n\n{to_text(url)}")
            except Exception as error:  # report and keep going; a missing snapshot shows as unverified
                blocks.append(f"URL: {url}\n\nSNAPSHOT FAILED: {error}")
        body = "\n\n".join(blocks)
        (OUT / f"{sid}.md").write_text(f"# {sid}: {title}\nRetrieved: {date.today()}\n\n{body}\n", encoding="utf-8")
        print(sid, len(body), "FAILED" if "SNAPSHOT FAILED" in body else "")


if __name__ == "__main__":
    main()
