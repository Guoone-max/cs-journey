import urllib.request
import json

url = "https://v1.hitokoto.cn/"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})

with urllib.request.urlopen(req) as response:
    print("状态码:", response.status)
    content = response.read().decode("utf-8")

data = json.loads(content)
print("句子:", data["hitokoto"])
print("来源:", data["from"])
