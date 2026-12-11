# @Version : 1.0
# @Author  : KediXu


count = 0
while True:
    print("hi while")
    count += 1
    if count == 3:
        break
    while True:
        print("Ok while")
        break
else:
    print("Hello While")

# 打印：三次hi while 2次Ok while

nums = [1, 2, 3, 4, 5, 6]
for i in nums:
    if i > 3:
        break
print("i=", i)
