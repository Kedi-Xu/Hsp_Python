# @Version : 1.0
# @Author  : KediXu

#python中零值为假，非零值为真
#布尔"与"
#x and y， 如果x为False，x and y 返回x的值，否则返回y的计算值

a = 10
b = 20
print(a and b) #20

#布尔"或"
#x or y， 如果x是True，它返回x的值，否则它返回y的计算值
print(a or b) #10

#布尔"非"
#not x， 如果x为True，返回false，如果x为false，返回true
print(not a and b) #False