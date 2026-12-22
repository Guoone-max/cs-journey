import requests

url = "https://v1.hitokoto.cn/"
headers = {"User-Agent": "Mozilla/5.0"}

r = requests.get(url, headers=headers)

print("状态码:", r.status_code)
data = r.json()
print("句子:", data["hitokoto"])
print("来源:", data["from"])
