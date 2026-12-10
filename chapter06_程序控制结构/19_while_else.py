# @Version : 1.0
# @Author  : KediXu

i = 0
while i < 3:
    print("Hello, Python", i)
    i += 1
    #演示中断
    if i == 1:
        break
else:
    print("i < 3 不成立，i = ", i)
