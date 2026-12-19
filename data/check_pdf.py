from pypdf import PdfReader

reader = PdfReader("data/handbook.pdf")
print("Pages:", len(reader.pages))
print(reader.pages[10].extract_text()[:1500])