#嵌套循环
'''
while 表达式1:
    while

'''
i=0
j=0
for i in range(1,4):#外层循环的行数
    for j in range(1,5):
        print('*',end='')
    print() #换行操作
for i in range(1,6):
    # *的个数与行数相同
    for j in range(1,i+1):
        print('*',end='')
    print()
print()
for i in range(1,6):
    for j in range(1,7-i):
        print('*',end='')
    print()#内层循环执行完毕之后换行

print()
#等腰三角形
'''
'''
for i in range(1,6):
    for j in range(1,6-i):
        print(' ',end='')
    for k in range(1,2*i):
        print('*',end='')
    print()





