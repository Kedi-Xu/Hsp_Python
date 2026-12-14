# @Version : 1.0
# @Author  : KediXu

# 1. 使用递归的方式求出斐波那契数列,给一个整数n，求出它对应的值是多少
sum = 0


def fibonacci(n):
    if n == 1 or n == 2:
        return 1
    # 如果n > 2，则对应的斐波那契数为n - 1和 n -2 对应的斐波那契数的和
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


print(fibonacci(8))
