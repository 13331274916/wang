#for else 遍历循环的扩展形式遇到break非正常终止
s=0 #用于存储累加和
for i in range(1,11):
    s+=i
else:
    print("1到10之间的累加和为:",s)
