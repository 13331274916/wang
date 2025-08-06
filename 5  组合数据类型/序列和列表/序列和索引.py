#序列是一个用于存储多个值的连续空间，每个值对应一个整数的编号成为索引
#正向递增索引
s='helloworld'
for i in range(0,len(s)):
    print(i,s[i],end='')
    print()
#逆向递减索引
for i in range(-len(s),0):
    print(i,s[i],end=' ')
print()
print(s[9],s[-1])