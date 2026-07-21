#demoTupleDict.py

#Tuple 연습

#함수 정의

def times(a,b):
    return a+b, a*b

#함수를 호출

result = times(3, 4)
print(result)

print("id: %s, name: %s" % ("kim", "김유신"))

args = (5, 6)
print(times(*args))

#형식변환
a = set((1, 2, 3))
print(a)
b= list(a)
print(b)
b.append(4)
print(b)