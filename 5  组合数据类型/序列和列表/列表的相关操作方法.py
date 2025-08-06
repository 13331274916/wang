s=['hello','world','python']
print('原列表',s,id(s))
#增加元素的操作
s.append('sql')
print('增加元素之后:',s)

#使用insert(index,x)在指定的index上插入元素x
s.insert(1,100)
print(s)
#列表元素的删除操作
s.remove('world')
print(s)

#使用pop(index)根据索引将元素取出，然后再删除
print(s.pop(1))
print(s)

#清楚列表所有元素
#s.clear()
#print(s,id(s))

#列表的反向
s.reverse()
print(s)

#列表的拷贝
new_s=s.copy()
print(s,id(s))
print(new_s,id(new_s))

#列表元素的修改操作
s[1]='s'
print(s)


