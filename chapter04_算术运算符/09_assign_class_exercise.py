# @Version : 1.0
# @Author  : KediXu

#交换a b值的第三种方法
a = 1
b = 2
print(f"交换前a={a}, b={b}")
a = a + b
b = a - b
a = a - b
print(f"交换后a={a}, b={b}")
