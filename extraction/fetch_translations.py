"""Fetch the English translation of each pilot poem from cn-poetry.com into a LOCAL folder.

The output (extraction/source-translations/) is git-ignored. The site states CC BY-NC 4.0,
but it has not confirmed where the translations come from, so the texts stay on this
machine: they are working copies for annotation and the LLM drafting step. Only poems
whose page names no translator belong in the set; the script reports an error if a page
does name one. Quote only short phrases in the repository.

Reads data/translations.csv (poem_id, source_url). Standard library only.
Usage (from the repository root):  python3 extraction/fetch_translations.py
"""
import csv
import re
import sys
import time
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "extraction" / "source-translations"
DELAY = 3  # seconds between requests (the site's robots.txt asks CCBot for 5)
UA = "krke-course-project (non-commercial research; one request per poem)"


class EnglishBlock(HTMLParser):
    """Collect the <p> texts inside <div class="... poem-eng-lines">."""

    def __init__(self):
        super().__init__()
        self.depth = 0      # div nesting inside the block, 0 = outside
        self.in_p = False
        self.paras = []
        self.buf = []

    def handle_starttag(self, tag, attrs):
        cls = dict(attrs).get("class") or ""
        if tag == "div" and (self.depth or "poem-eng-lines" in cls.split()):
            self.depth += 1
        elif tag == "p" and self.depth:
            self.in_p, self.buf = True, []
        elif tag == "br" and self.in_p:
            self.buf.append("\n")

    def handle_endtag(self, tag):
        if tag == "p" and self.in_p:
            self.in_p = False
            self.paras.append("".join(self.buf).strip())
        elif tag == "div" and self.depth:
            self.depth -= 1

    def handle_data(self, data):
        if self.in_p:
            self.buf.append(data)


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = list(csv.DictReader(open(ROOT / "data" / "translations.csv", encoding="utf-8")))
    bad = 0
    for i, row in enumerate(rows):
        pid, url = row["poem_id"], row["source_url"]
        if i:
            time.sleep(DELAY)
        try:
            p = EnglishBlock()
            p.feed(fetch(url))
        except Exception as e:  # network or HTTP error
            print(f"FAIL  {pid}: {e}")
            bad += 1
            continue
        lines = [t for t in p.paras if t]
        credit = [t for t in lines if re.search(r"translator", t, re.I)]
        text = [t for t in lines if t not in credit]
        if not text:
            print(f"FAIL  {pid}: no English block found")
            bad += 1
            continue
        if credit:
            print(f"FAIL  {pid}: the page names a translator ({credit[0]}); replace this poem")
            bad += 1
            continue
        header = [f"# {pid}", f"# source: {url}", f"# fetched: {time.strftime('%Y-%m-%d')}",
                  "# credit: CN-Poetry.com editorial team (translator not named on the page)",
                  "# licence stated by the site: CC BY-NC 4.0 (provenance unconfirmed)", "# LOCAL WORKING COPY. Do not commit or publish."]
        (OUT / f"{pid}.txt").write_text("\n".join(header + [""] + text) + "\n", encoding="utf-8")
        print(f"OK    {pid:22s} {len(text)} paragraphs")
    print("\nAll fetched." if not bad else f"\n{bad} failed.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
