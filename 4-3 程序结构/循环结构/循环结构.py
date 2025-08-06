#遍历for循环结构
for i in 'hello':
    print(i)
#range()函数，Python中的内置函数,产生一个[n,m)的证书序列，包含n，但是不包含m
for i in range(1,11):
    if i%2==0:print(i,'这是一个偶数')
    else:print(i,'这是一个奇数')
#遍历for计算存储累加和
s=0
for i in range(1,11):
    s+=i
print(s)
#判断100-999的水仙花数
for i in range(100,1000):
    x=i//100 #百位数
    y=(i//10)%10 #十位数
    z=i%10   #个位数
    if x**3+y**3+z**3==i:print(i)
#for else扩展循环结构







