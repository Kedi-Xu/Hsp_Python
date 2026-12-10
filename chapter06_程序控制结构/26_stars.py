# @Version : 1.0
# @Author  : KediXu

# 总层数
total_level = 9

# i控制层数
for i in range(1, total_level + 1):
    # k控制输出空格
    for k in range(total_level - i):
        print(" ", end="")
    # 用j控制每层输出的*个数
    for j in range(2 * i - 1):
        # 这里的end="" 表示输出不换行
        if j == 0 or j == 2 * i - 2 or i == total_level:
            print("*", end="")
        else:
            print(" ", end="")
    # 每层输出后，换行
    print("")
