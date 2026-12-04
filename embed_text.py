import os
import requests
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("DASHSCOPE_KEY")

url = "https://dashscope.aliyuncs.com/compatible-mode/v1/embeddings"
headers = {
    "Authorization": f"Bearer {key}",
    "Content-Type": "application/json"
}
data = {
    "model": "text-embedding-v4",
    "input": "离心泵轴承温度超过75度先查润滑",
    "dimensions": 1024,
    "encoding_format": "float"
}

r = requests.post(url, headers=headers, json=data)
print("状态码: ", r.status_code)

v = r.json()["data"][0]["embedding"]
print("向量维度: ", len(v))
print("前 3 个分量: ", v[:3])
