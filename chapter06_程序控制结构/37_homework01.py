# @Version : 1.0
# @Author  : KediXu

money = 100000
count = 0
# while用来无限循环
while True:
    if money > 50000:
        count += 1
        money = 0.95 * money
    elif 1000 <= money:
        count += 1
        money = money - 1000
    else:
        break
print(f"可以经过{count}次路口,剩余的钱为{money}")
