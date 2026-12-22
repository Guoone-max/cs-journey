person = {"name": "小明", "age": 18}
print("名字:", person["name"])
print("年龄:", person["age"])

person["city"] = "北京"
print("加了城市后:", person)

person["age"] = 19
print("改完年龄后:", person)
print("有 age 吗:", "age" in person)
print("有 sex 吗:", "sex" in person)
if "sex" in person:
    print("性别:", person["sex"])
else:
    print("没有 sex 这个键，跳过")
