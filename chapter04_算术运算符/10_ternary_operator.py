# @Version : 1.0
# @Author  : KediXu

#用三元运算符找到两个数中较大的数
a = 10
b = 80
max = a if a > b else b
print(f"max={max}")

a = 100
b = 2000
c = 1000
max1 = a if a > b else b
max2 = max1 if max1 > c else c
print(f"max={max2}")

#一条语句完成的方法：(嵌套，但可读性差)
max = (a if a > b else b) if (a if a > b else b) > c else c
print(f"max={max}")


