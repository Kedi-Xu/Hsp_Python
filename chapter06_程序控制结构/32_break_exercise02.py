# @Version : 1.0
# @Author  : KediXu


for i in range(1, 4):
    name = input("请输入用户名：")
    pwd = input("请输入密码：")
    if name == "张无忌" and pwd == "888":
        print("登陆成功")
        break
    else:
        print(f"你还有{3 - i}次机会")
