# @Version : 1.0
# @Author  : KediXu

class_num = 3
student_num = 5
# 统计所有班级的总分
total = 0.0
pass_num = 0

# 循环处理三个班级
for j in range(1, class_num + 1):

    # 统计一个班的
    sum = 0.0
    for i in range(1, student_num + 1):
        score = float(input(f"请输入第{j}个班第{i}个学生的成绩："))
        if score >= 60.0:
            pass_num += 1
        sum += score

    print(f"第{j}个班级的情况：平均分{sum / 5}")
    # 所有班级的总分
    total += sum

# 输出所有班级的平均分和及格人数
print(f"所有班级的平均分{total / (student_num * class_num)} 及格人数{pass_num}")
