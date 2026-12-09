# @Version : 1.0
# @Author  : KediXu

#python 根据该变量使用的上下文（即当前值）在运行时决定的类型
var1 = 10
print(type(var1))
var1 = 1.1
print(type(var1))
var1 = "HspEdu"
print(type(var1))

var2 = 10
var3 = 1.2
var4 = var2 + var3
print("var4=", var4, "var4的类型：", type(var4))
var2 = var2 + 0.1
print("var2=", var2, "var2的类型：", type(var2))