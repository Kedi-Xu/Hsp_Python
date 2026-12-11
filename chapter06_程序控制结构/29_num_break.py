# @Version : 1.0
# @Author  : KediXu

# 演示random.randint()

import random

count = 0
while True:
    n = random.randint(1, 100)
    count += 1
    if n == 97:
        break
print(f"用了{count}次找到97")
