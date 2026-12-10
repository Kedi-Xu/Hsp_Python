# @Version : 1.0
# @Author  : KediXu

# 思路：1. 打整个矩形 2.打一半三角形 3.打上下倒三角，保证每层数量一样
# 4.打出实心菱形

total_level = 10
half_level = total_level // 2
# 用i控制层数
for i in range(1, half_level + 1 ):
    # 打上半
    # k控制输出空格
    for k in range(half_level - i):
        print(" ", end="")
    for j in range(2 * i - 1):
        if j == 0 or j == 2 * i - 2:
            print("*", end="")
        else:
            print(" ", end="")

    print("")

for i in range(half_level - 1, 0, -1):
    for k in range(half_level - i):
        print(" ", end="")
    for j in range(2 * i - 1):
        if j == 0 or j == 2 * i - 2:
            print("*", end="")
        else:
            print(" ", end="")

    print("")
