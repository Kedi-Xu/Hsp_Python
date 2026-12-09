# @Version : 1.0
# @Author  : KediXu

# 1. 赋值运算符案例
num1 = 100
i = 100
i += 100 # i = i + 100
print("i=", i)

i -= 100 # i = i - 100
print("i=", i)

i *= 3 # i = i *3
print("i=", i)

# 2. 交换ab两个变量的值，进行交换并打印结果
a = 30
b = 40
print(f"没有交换前 a = {a}, b = {b}")

temp = a
a = b
b = temp
print("a=", a)
print("b=", b)

'''
在python中支持一个简单的方式实现变量交换
x , y = y , x
'''

print(f"没有交换前 a = {a}, b = {b}")
a , b = a , b
print("交换后： a=", a)
print("b=", b)

