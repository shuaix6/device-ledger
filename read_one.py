from pypdf import PdfReader

r = PdfReader("手册/格兰富_潜污泵_AP80-100安装使用说明书.pdf")
print("页数：", len(r.pages))
print(r.pages[0].extract_text()[:300])