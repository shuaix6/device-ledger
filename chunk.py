import os

files = os.listdir("文本")

for size in (200, 500, 1000):
    total = 0
    for name in files:
        if name.endswith(".txt"):
            text = open(os.path.join("文本", name), encoding="utf-8").read()
            text = text.replace("\n", "")
            pieces = []
            for i in range(0, len(text),size):
                pieces.append(text[i:i + size])
            total = total + len(pieces)

    print(size, "字组：合计", total, "片")
