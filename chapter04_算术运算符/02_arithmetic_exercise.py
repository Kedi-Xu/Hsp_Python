# @Version : 1.0
# @Author  : KediXu

#假如还有97天放假，问：合XX个星期零XX天
#思路分析： 1. 定义变量 days week left_day  2.找计算方法  3.输出信息
days = 97
week = days // 7
left_day = days % 7
print("还有" + str(week) + "个星期" + str(left_day) + "天放假")
print(f"假如还有{days}天放假，则：合{week}个星期 零{left_day}天")

#定义一个变量保存华氏温度，华氏温度转换摄氏温度的公式为： 5/9*(华氏温度-100)
#求出华氏温度对应的摄氏温度
F = 234.5
C = 5 / 9 * (F-100)
print(f"华氏温度{F}对应的摄氏温度为{C}" )
#.2f规定了小数点保留2位
print("华氏温度 %.2f 对应的摄氏温度 %.2f" %(F, C))