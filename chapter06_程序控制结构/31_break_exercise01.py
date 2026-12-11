# @Version : 1.0
# @Author  : KediXu

sum = 0
#range前闭后开
for i in range(1,101):

    sum += i
    if sum > 20:
        break
print(f"i的和第一次大于20时的值是{i}")