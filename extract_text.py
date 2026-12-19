from pypdf import PdfReader

reader = PdfReader("data/handbook.pdf")
with open("data/handbook.txt", "w", encoding="utf-8") as f:
    for i, page in enumerate(reader.pages, start=1):
        f.write(f"\n\n=== PAGE {i} ===\n")
        f.write(page.extract_text() or "")
print("Done:", len(reader.pages), "pages saved")