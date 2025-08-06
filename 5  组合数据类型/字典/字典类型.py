#字典直接创建
d={10:'dog',20:'cat',30:'pet'}
print(d)
#当我们的键相同是，会进行覆盖

#zip函数
lst1=[10,20,30,40]
lst2=['cat','dog','pet','zoo','car']
zipobj=zip(lst1,lst2)
print(zipobj)
#print(list(zipobj))
d1=dict(zipobj)
print(d1)

#使用内置函数创建
d=dict(cat=10,dog=20)#左侧cat是key，右侧的是value
print(d)
t=(10,20,30)
print({t:10}) #元组可以当成键使用

