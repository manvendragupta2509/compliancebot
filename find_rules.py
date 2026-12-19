import re

keywords = ["fire", "affidavit", "built-up area", "land", "faculty", "deficiency", "library", "no objection"]

text = open("data/handbook.txt", encoding="utf-8").read()
pages = re.split(r"=== PAGE (\d+) ===", text)

# pages = ['', '1', 'text of page 1', '2', 'text of page 2', ...]
for i in range(1, len(pages), 2):
    page_no = pages[i]
    for line in pages[i + 1].split("\n"):
        low = line.lower()
        if any(k in low for k in keywords) and ("shall" in low or "must" in low or "minimum" in low or "required" in low):
            print(f"[p.{page_no}] {line.strip()}")