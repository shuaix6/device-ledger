import logging
import os
from pypdf import PdfReader

logging.getLogger("pypdf").setLevel(logging.ERROR)

os.makedirs("文本", exist_ok=True)
files = os.listdir("手册")
total = 0

for name in files:
    if name.lower().endswith(".pdf"):
        path = os.path.join("手册", name)
        r = PdfReader(path)
        chars = 0
        full = ""
        for page in r.pages:
            text = page.extract_text() or ""
            chars = chars + len(text)
            full = full + text + "\n"
        print(name, "→", len(r.pages), "页 /", chars, "字")
        total = total + chars
        out = os.path.join("文本", name[:-4] + ".txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(full)

print("合计:", total, "字") 
