s=[1,5,45,78,100]
#排序 默认是升序
s.sort()  #排序是在原列表的基础上进行的，不会产生新的列表对象
print('升序：',s)
#排序，降序
s.sort(reverse=True)
print('降序',s)

print('----------')
s1=['banana','apple','Cat','Drange']
print(s1)
s1.sort()
print(s1)
s1.sort(reverse=True)
print(s1)
#忽略大小写进行比较
s1.sort(key=str.lower)
print(s1)

