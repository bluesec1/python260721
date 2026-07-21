#딕셔너리(사전식 구조)
colors = {"apple":"red", "kiwi":"blue"}
#입력
colors["banana"] = "yellow"
print(colors)
print(len(colors))
#수정
colors["apple"] = "blue"

#삭제
del colors["kiwi"]
print(colors)

#반복문
for item in colors.items():
    print(item)