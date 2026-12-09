# @Version : 1.0
# @Author  : KediXu

#and是种“短路运算符”，只有当第一个为True时才去验证第二个
score = 70
#判断成绩是否在60-80之间
print(score >= 60 and score <= 80)

if (score >= 60 and score <= 80):
    #为真就执行下面的语句
    print("成绩还不错~")

a = 1
b = 99

print(a and b)
print((a > b) and b) #False
print((a < b) and b) # 99