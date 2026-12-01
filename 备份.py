"""一键备份：把代码、日志、记忆、原始手册打包成一个 zip，放到移动硬盘 H 盘。

用法：在终端跑 `python 备份.py`（在 python-learn 目录里）
      或者 VS Code 里打开这个文件，点右上角运行按钮。

谁在用：2026-12-01 建。之前规则是「每周日自动备份」，实际 45 天只备过一次（10-18），
        改成手动脚本 —— 想起来就跑一次，比记日子可靠。
"""

import os
import zipfile
from datetime import datetime

# 要备份的两个目录
SRC_DIRS = [
    r"C:\Users\kyrie\Desktop\python-learn",
    r"C:\Users\kyrie\WorkBuddy\kyrie的workbuddy空间",
]

# 不收的目录：能一键重建的，或者纯体积
SKIP_DIRS = {
    ".venv",       # 虚拟环境，pip install 一次就回来
    "__pycache__", # Python 缓存
    "_practice",   # 练习文件，不进仓库
    "文本",         # PDF 抽出来的纯文本，跑 parse_doc.py 95 秒重建
    "片",           # 切片 jsonl，跑 chunk.py 2 秒重建
}

# 备份落在哪：优先移动硬盘 H，没插就落 D
DEST = r"H:\WorkBuddy_Backup"
if not os.path.isdir(r"H:\\"):
    DEST = r"D:\WorkBuddy_Backup"

os.makedirs(DEST, exist_ok=True)
stamp = datetime.now().strftime("%Y%m%d-%H%M")
out = os.path.join(DEST, "backup_" + stamp + ".zip")

count = 0
skipped = 0

with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for src in SRC_DIRS:
        for root, dirs, names in os.walk(src):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            for n in names:
                p = os.path.join(root, n)
                arc = os.path.relpath(p, os.path.dirname(src))
                try:
                    z.write(p, arc)
                    count = count + 1
                except OSError as e:
                    skipped = skipped + 1
                    print("[跳过]", p, "→", e)

size = os.path.getsize(out) / 1048576
print("打包完成：", count, "个文件（跳过", skipped, "个）")
print("大小：", round(size, 1), "MB")
print("位置：", out)
