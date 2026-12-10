# @Version : 1.0
# @Author  : KediXu


score = int(input("请输入成绩[整数]:"))
if 0 <= score <= 100:
    if score == 100:
        print("奖励一台BMW")
    elif 80 < score <= 99:
        print("奖励一台iphone13")
    elif 60 < score <= 80:
        print("奖励一个ipad")
    else:
        print("没有奖励")
else:
    print(score,"不在0-100")