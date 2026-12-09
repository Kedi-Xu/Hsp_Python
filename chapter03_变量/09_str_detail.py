# @Version : 1.0
# @Author  : KediXu

#字符串使用注意事项
#试用引号（' 或 "） 包括起来，创建字符串
str1 = 'tom说"：Hello"'
print(str1)

# 用三个单引号'''内容'''，或者三个双引号"""内容"""可以使字符串内容保持原样输出
# 在输出格式比较复杂的内容有用

content = """总结：
1.单词：
Kmf1400  多过几遍过到滚瓜烂熟
等价词 bbgre  这两个都要滚瓜烂熟
刷verbal的时候收录生词"""

print(content)

# 在字符串前加 'r', 可以使整个字符串不被转义

#讲解字符串的驻留机制
#这个机制可以提升效率和节约内存
str1 = "Hello"
str2 = "Hello"
str3 = "Hello"

# id()函数是，可以返回对象/数据的内存地址
print("str1的地址：", id(str1))
print("str2的地址：", id(str2))
print("str3的地址：", id(str3))

# PyCharm做了优化
str1 = "abc123#"
str2 = "abc123#"
print(id(str1), id(str2), id(str3))

num1 = -100
num2 = -100
print("-------")
print(num1, id(num1))
print(num2, id(num2))