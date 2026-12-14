import urllib.request
import urllib.error
import json

url = "https://v1.hitokoto.cn/"

with open("quotes.txt", "a", encoding="utf-8") as f:
    for i in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=10) as response:
                content = response.read().decode("utf-8")
            data = json.loads(content)
            line = data["hitokoto"] + " —— " + data["from"]
            print(i + 1, line)
            f.write(line + "\n")
        except Exception as e:
            print("第", i + 1, "次失败:", e)
