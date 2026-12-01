import logging
import os
from pypdf import PdfReader

logging.getLogger("pypdf").setLevel(logging.ERROR)

files = os.listdir("手册")
total = 0

for name in files:
    if name.lower().endswith(".pdf"):
        path = os.path.join("手册", name)
        r = PdfReader(path)
        chars = 0
        for page in r.pages:
            chars = chars + len(page.extract_text() or "")
        print(name, "→", len(r.pages), "页 /", chars, "字")
        total = total + chars

print("合计:", total, "字") 
