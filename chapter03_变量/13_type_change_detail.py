# @Version : 1.0
# @Author  : KediXu

#显式类型转换注意事项
# 1. 不管什么值的int, float都可以转成str,str(x)将对象x转换为字符串
n1 = 100
n2 = 123.65
print(str(n1), "n1的类型：", type(n1))
print(str(n2))

# 2. int转成float，会增加小数部分，反之会去掉小数部分
print(float(n1))
print(int(n2))

# 3. str转int，float，使用int(x)，float(x)将对象转成int/float
n3 = "12.3"
print(float(n3))
# 4. 在将str类型转换成基本数据类型时，要确保str值能够转成有效的数据，比如123可以转整数，但Hello和float不行
n4 = "123"
print(float(n4))

i = 10
j = float(i)
print("i的值：", i, "i的类型：", type(i))
print("j的值：", j, "j的类型：", type(j))

k = str(i)
print("k的值：", k, "k的类型：", type(k))