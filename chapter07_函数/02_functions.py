# @Version : 1.0
# @Author  : KediXu

# 1
def cry():
    print("小猫喵喵叫~")

cry()


# 2
def cal01():
    total = 0
    for i in range(1, 10001):
        total += i
    print(total)

cal01()


# 3
def cal02(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    print("total=", total)

cal02(10)


# 4
# print是把结果展示出来，return是把结果返回给调用函数的地方，让其他代码继续使用
def get_sum(n1, n2):
    return n1 + n2

result = get_sum(11, 12)
print(result)

# 5
def cal04():
    n1 = float(input("请输入一个数："))
    n2 = float(input("请输入一个数："))
    oper = input("请输入运算符 +,-,*,/:")
    res = 0.0
    if oper == "+":
        res = n1 + n2
    elif oper == "-":
        res = n1 - n2
    elif oper == "*":
        res = n1 * n2
    elif oper == "/":
        res = n1 / n2
    else:
        print("输入的运算符不对.")
    print(n1, oper, n2, "=", res)

cal04()