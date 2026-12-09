# @Version : 1.0
# @Author  : KediXu

#bool类型的基本使用

num1 = 100
num2 = 200

if num1 < num2:
    print("num1 > num2")

result = num1 > num2
print(result)

# 布尔类型可以和其他数据类型进行比较，比如数字、字符串等
#在比较时，python会将True视为1，False视为0

b1 = False
b2 = True
print(b1 + 10)

if b1 == 0:
    print("Ok")

if b2 == 1:
    print("Hi")


#python中，非0被视为真值，0被视为假值
if 0:
    print("哈哈")

if -1:
    print("haha")