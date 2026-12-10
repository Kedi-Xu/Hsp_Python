# @Version : 1.0
# @Author  : KediXu

# range是前闭后开,默认的step是1
# r1 = range(1,6,1)
r1 = range(1, 6)
print(list(r1))

r2 = range(0, 6)
print("r2=", list(r2))

r3 = range(1, 10, 2)
print("r3=", list(r3))

r4 = range(1,10000)
#for i in range(1, 10):
for i in r4:
    print("Hello, Python", i)
