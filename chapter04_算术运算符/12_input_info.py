# @Version : 1.0
# @Author  : KediXu

# 要求：可以从控制台接收用户信息

name = input("请输入姓名：")
age = input("请输入年龄：")
score = input("请输入成绩：")

print("输入的信息如下：")
print("name:", name)
print("age:", age)
print("score:", score)

#从控制台接受的都是string类型，想进行运算则需要转换
print(type(age))
print(type(score))

#也可以在接收的时候直接转换成需要的类型
age = int(input("请输入年龄:"))
print(type(age))