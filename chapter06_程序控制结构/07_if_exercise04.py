# @Version : 1.0
# @Author  : KediXu


num1 = 6
num2 = 24
sum = num1 + num2

if sum % 5 == 0 and sum % 3 == 0:
    print(f"{num1} + {num2} = {sum},{sum}能被5和3整除")
else:
    print(f"{num1} + {num2} = {sum},{sum}不能被5和3整除")