#使用小括号创建元组
t=('hello',(10,20,30),'py','world')
print(t)

#使用内置函数创建元组
t1=tuple('helloworld')
print(t1)

t2=tuple((10,20,30))
print(t2)

print('10在元组中是否存在',(10 in t2))
print('10在元组中不存在',(10 not in t2))
print('max():',max(t2))
print('min():',min(t2))
print('len',len(t2))
print(t2.index(10))
print('t.count',t2.count(10))
#如果元组中只有一个元素，，不可以省略
y=(10,)
print(y,type(y))

#元组的删除
del t2
