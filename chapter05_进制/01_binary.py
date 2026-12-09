# @Version : 1.0
# @Author  : KediXu

#2进制
print(0b111)
print(0B111)

#8进制
print(0o111)
print(0O111)

#10进制
print(111)

#16进制
print(0x111)
print(0X111)

print("---------")

print(0o234)
print(0x23A)
print(0b110001100) #396
print(0o2456)#1326
print(0xA45) #2629

print("------十进制(整数)转二进制------")
print(bin(34))
print(bin(123))

print("------十进制转八进制------")
print(oct(131))
print(oct(678))

print("------十进制转十六进制------")
print(hex(237))
print(hex(8912)) #0x22D0

print("------二进制转八进制------")
print(oct(0b11100101)) # 0o345

print("------二进制转十六进制------")
print(hex(0b1110010110)) #0x296

print("------八进制转二进制")
#python的bin()会自动省略二进制前无意义的0
print(bin(0o1230))# 0b001 010 011 000

print("------十六进制转二进制")
print(bin(0xAB29)) # 0b1010 1011 0010 1001