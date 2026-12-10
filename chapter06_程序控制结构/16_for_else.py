# @Version : 1.0
# @Author  : KediXu

#for-else使用案例
nums = [1,2,3]
for i in nums:
    print("Hello Python",i)
    if i == 2:
        break #中断-提前结束for

else:
    print("没有循环数据了")