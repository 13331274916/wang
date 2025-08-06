s='helloworld'
#切片操作
s1=s[0:5:2] #索引从0开始到5结束，不包含5
print(s1)
print(s[:5:1])
print(s[:5:])
print(s[::1]) #包含最后一个元素
print(s[5::])