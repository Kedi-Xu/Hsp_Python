# @Version : 1.0
# @Author  : KediXu

def test(n):
    if n > 2:
        test(n - 1)
    # else:
    #     print(n)
    print("n =", n)

test(4)

print("--------------")

def factorial(n):
    if n == 1:
        return 1
    else:
        return factorial(n - 1) * n

print(factorial(4))