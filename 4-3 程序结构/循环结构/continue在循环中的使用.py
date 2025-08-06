'''
语法结构
continue 的作用是跳过本次循环的后续代码，二继续执行下一次循环操作

'''
s=0
i=1
while i<=100:
    if i%2==1:
        i=i+1
        continue
    else:
        s+=i
        i+=1
print('1-100间的偶数和',s)

