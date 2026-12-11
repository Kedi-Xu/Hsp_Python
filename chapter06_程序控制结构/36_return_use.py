# @Version : 1.0
# @Author  : KediXu


def f1():
    for i in range(1, 5):
        if i == 3:
            # return就是跳出函数
            return
            # break
        print("i=", i)
    print("结束了for")

f1()
# i = 1, i = 2
