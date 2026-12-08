# @Version : 1.0
# @Author  : KediXu

# 浮点数科学计数法
n5 = 5.12e2 # 表示5.12乘以10^2
n6 = 5.12E-2 # 表示5.12除以10^2
print("n5=" ,n5)
print("n6=" ,n6)

# 浮点类型计算后，存在精度的损失，可以使用Decimal类进行精确计算
#1. 为了避免浮点数的精度问题，可以使用Decimal类进行精确计算
#2. 如果使用Decimal类，需要导入Decimal类
from decimal import Decimal

a = 8.1/3
b = Decimal("8.1" ) / Decimal("3")
print("a=" ,a)
print("b=" ,b)

