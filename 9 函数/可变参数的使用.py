#定义个数可变的位置函数
def fun(*para):
    print(type(para))
    for i in para:
        print(i)
fun(1,5,3,6)#传入多个数据并且是元组形式
fun(*[1,58,6,85])#解包参数
def fun2(**k):
    print(type(k))
    for key,value in k.items():
        print(key,value)

fun2(name='w',age=18,height=178)


