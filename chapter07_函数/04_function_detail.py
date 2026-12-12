# @Version : 1.0
# @Author  : KediXu

# 同名函数，就近原则
# python没有重载原则
def cry(n):
    print("cry() hi")


def cry():
    print("cry() ok")


cry()


# 5. 传递的实参和定义的形参顺序和个数必须一致
def car_info(name, price, color):
    print(f"name-{name},price-{price},color-{color}")


car_info("宝马", 50000, "红色")


# 6. 函数可以有多个返回值
def f2(n1, n2):
    return n1 + n2, n1 - n2


r1, r2 = f2(10, 20)
print(f"r1={r1}, r2={r2}")


# 7. 函数支持关键字参数
def book_info(name, price, author, amount):
    print(f"name-{name},price-{price},author-{author},amount-{amount}")


# 通常调用方式
book_info("红楼梦", 60, "曹雪芹", 30000)
book_info("红楼梦", "曹雪芹", 60, 30000)

print("--------关键字参数--------")
book_info(name="红楼梦", author="曹雪芹", amount=30000, price=60)


# 8. 函数支持默认参数
# 定义函数时，可以给参数提供默认值，调用函数时，指定了实参，则以指定为准，没有指定，就以默认值为准
def book_info2(name='<<thinking in python', price=66.8, author='龟叔', amount=1000):
    print(f"name-{name},price-{price},author-{author},amount-{amount}")


# 调用测试
book_info2("Java", 999, "龟叔")


# 9. 函数支持可变参数/不定长参数 应用场景：当调用函数时，不确定传入多少个实参的情况
# 比如我们要计算多个数的和，但是不确定是几个数 *[0到多]
def sum(*args):
    print(f"args->{args} 类型是->{type(args)}")
    total = 0

    # 对args进行遍历，即对元组遍历
    for ele in args:
        total += ele
    return total


result = sum(1, 2, 3, 4, 100, 100)
print(f"result->{result}")


# 10. 函数的可变参数/不定长参数 还支持多个关键字参数，也就是 多个"形参名= 实参值"
def person_info(**args):
    # 输出agrs的数据和类型
    print(f"agrs->{args} 类型->{type(args)}")

    for arg_name in args:
        print(f"参数名->{arg_name} 参数值->{args[arg_name]}")


person_info(name='hsp', age=18, email="hsp@qq.com")


# 11. python调用另一个.py文件中的函数怎么完成

def add(x, y):
    print(x + y)
