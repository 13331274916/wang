s=['hello','world','python','php']
#1.for循环
for i in s:
    print(i)



#2.for循环加range len()
for i in range(0,len(s)):
    print(i,s[i])
print()
#3.使用内置函数 enumerarte
for i,item in enumerate(s):
    print(i,item)