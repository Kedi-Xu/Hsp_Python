# @Version : 1.0
# @Author  : KediXu


b = True
if b == False:
    print("a")
elif b:
    print("b") #多分支是多选一，找到True就不往下了
elif not b:
    print("c")
else:
    print("d")