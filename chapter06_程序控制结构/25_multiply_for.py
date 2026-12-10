# @Version : 1.0
# @Author  : KediXu

for i in [0, 1]:
    for j in [0, 1, 2]:
        print("i=", i, "j=", j)

print("-----------")
count = 0
for i in range(2):
    for j in range(3):
        for k in range(2):
            print("i=", i, "j=", j)
            count += 1
            print(count)
