s=0 #存储累加和
i=1 #初始化变量
while i<11:
    s+=i

    if s>20:
        print('累加和大于20，当前数是:',i)
        break
    i+=1
print(s)
#在遍历循环中的使用
for i in 'hello':
    print(i)
    if i =='l':break