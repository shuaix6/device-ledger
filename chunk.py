import os

CHUNK = 500
files = os.listdir("文本")
total = 0

for name in files:
    if name.endswith(".txt"):
        text = open(os.path.join("文本", name), encoding="utf-8").read()
        text = text.replace("\n", "")
        pieces = []
        for i in range(0, len(text), CHUNK):
            pieces.append(text[i:i + CHUNK])
        total = total + len(pieces)
        print(name, "→",len(text), "字 /", len(pieces), "片")

print("合计:", total, "片")