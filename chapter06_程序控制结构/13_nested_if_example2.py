# @Version : 1.0
# @Author  : KediXu

month = int(input("请输入月份（1-12）："))
if 1 <= month <= 12:
    age = int(input("请输入年龄："))

    if age > 0:
        if 4 <= month <= 10:  # 旺季
            if age > 60:
                print("老人票价：20")
            elif age < 18:
                print("儿童半价票：30")
            else:
                print("成人票价：60")
        else:  # 淡季
            if 18 <= age <= 60:
                print("成人票：40")
            else:
                print("其他：20")
    else:
        print("输入的年龄无效")

else:
    print("输入的月份无效")
