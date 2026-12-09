# @Version : 1.0
# @Author  : KediXu

#or是一种短路运算符，只有当第一个为False时才去验证第二个
#也就是说，如果第一个为True，就直接返回第一个的值

score = 70

print(score <= 60 or score >= 80) #false

if score <= 60 or score >= 80:
    print("Hi")

a = 1
b = 99

print(a or b) # 1
print((a > b) or b) # 99
print((a < b) or b) # True