# @Version : 1.0
# @Author  : KediXu

# 定义一个列表，可以视为一个数据集
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print(nums, type(nums))

#每次循环的时候，依次将nums中的值取出赋给i
for i in nums:
    print("Hello world", i)

print("----------")
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(nums, id(nums), nums[0], id(nums[0]))

