def get_sum(n):
    #n是形式参数
    s=0
    for i in range(1,n+1):
        s+=i
    print('1到%d的累加和是%d'%(n,s))

#调用的具体数字成为实际参数
get_sum(10) #1-10之间的累加和
get_sum(100) #1-100的累加和
get_sum(555)