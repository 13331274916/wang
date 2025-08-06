d=dict(hello=10,world=20,python=30)
print(d)
#访问字典中的元素
#(1) 使用d[key]
print('字典中的键',d['hello'])
#(2) 使用d.get()
print(d.get('hello'))
#二者之间有区别，如果字典中没有元素d[key]报错，
#字典的遍历
for i in d.items():
    print(i)
for i in d:
    print(i)
for key,value in d.items():
    print(key,value)
