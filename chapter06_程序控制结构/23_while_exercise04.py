# @Version : 1.0
# @Author  : KediXu

i = 1
max_num = 100
count = 0
sum = 0
while i <= max_num:
    if i % 9 == 0 :
        print(i)
        count += 1
        sum += i
    i += 1

print(f"总共有{count}个是9的倍数的整数，总和是{sum}")
