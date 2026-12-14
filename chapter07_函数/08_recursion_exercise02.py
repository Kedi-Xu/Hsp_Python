# @Version : 1.0
# @Author  : KediXu

def peach(day):
    if day == 10:
        return 1
    # 如果是1<=day<10的范围就是从后一天开始推导
    else:
        return (peach(day + 1) + 1) * 2


print("最初的桃子数为", peach(1))
