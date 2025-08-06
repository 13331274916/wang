#第一种创建列表的方式
s=['hello','world','100']
print(s)
s[0]='1'
print(s)
#可以使用内置的函数list（）创建列表
s1=list('helloworld')
print(s1)
s2=list(range(1,10,2)) #从一开始到10结束，不包含10
print(s2)
print(s+s1+s2)
print(s*3)
print(len(s))
print(max(s))
print(s1.index('e'))
#列表的删除操作
s3=[10,20,30]
print(s3)
del s3
    
