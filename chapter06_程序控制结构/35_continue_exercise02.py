# @Version : 1.0
# @Author  : KediXu

for i in range(0,2):
    for j in range(1,4):
        if j == 2:
            continue
        print("i=",i, "j=",j)

# i = 0, j = 1
# i = 0, j = 3
# i = 1, j = 1
# i = 1, j = 3
