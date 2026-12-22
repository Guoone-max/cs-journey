import requests

url = "https://v1.hitokoto.cn/"
headers = {"User-Agent": "Mozilla/5.0"}

lines = []
for i in range(5):
    try:
        r = requests.get(url, headers=headers, timeout=10)
        r.raise_for_status()
        data = r.json()
        if "from" in data:
            source = data["from"]
        else:
            source = "未知"
        line = data["hitokoto"] + " —— " + source
        print(i + 1, line)
        if line not in lines:
            lines.append(line)
    except Exception as e:
        print("第", i + 1, "次失败:", e)

print("一共抓到", len(lines), "句")

with open("quotes.txt", "a", encoding="utf-8") as f:
    for line in lines:
        f.write(line + "\n")
