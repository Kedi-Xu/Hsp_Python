# @Version : 1.0
# @Author  : KediXu

#1. 当条件表达式为True时，就会执行代码块，如果为False，就不执行
# if 4 > 1:
#     print("Ok1")
#     print("Ok2")
#     print("Ok3")

#最短的缩进对较长的有包含关系，缩进前后没有要求
#但是每个代码块应具有相同的缩进长度（TAB或者相同个数的空格）
if 100 > 20:
    print("Ok4")
    print("Ok5")
    if 8 > 2:
        print("Ok6")