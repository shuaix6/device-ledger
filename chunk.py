import json
import os

os.makedirs("片", exist_ok=True)
files = os.listdir("文本")

for size in (200, 500, 1000):
    out = os.path.join("片", str(size) + ".jsonl")
    count = 0
    with open(out, "w", encoding="utf-8") as f:
        for name in files:
            if name.endswith(".txt"):
                text = open(os.path.join("文本", name), encoding="utf-8").read()
                text = text.replace("\n", "")
                k = 0
                for i in range(0, len(text), size):
                    row = {"file": name, "idx": k, "text": text[i:i + size]}
                    f.write(json.dumps(row, ensure_ascii=False) + "\n")
                    k = k + 1
                count = count + k

    print(size, "字组:", count, "片 →", out)
