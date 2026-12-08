# @Version : 1.0
# @Author  : KediXu

#格式化输出案例

age = 18
score = 99.1
gender = "Male"
name = "Jack"

# %操作符输出
print("个人信息： %s  %d  %s  %.2f" % (name, age, gender, score) )

# format() 函数
print("个人信息：{} {} {}" .format (name, age, gender) )

# f-strings
print(f"个人信息： {name} {age} {score} {gender}")