sentences = ["第一句", "第二句", "第三句"]
sentences.append("第四句")
for s in sentences:
    print(s)
print("第一句:", sentences[0])
print("第二句:", sentences[1])
print("最后一句:", sentences[-1])
print("一共", len(sentences), "句")
sentences[0] = "改过的第一句"
print("现在第一句:", sentences[0])
