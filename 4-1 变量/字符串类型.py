city='天津'
address='天津市宝坻区香江大街3号'
print(city,'\n')
print(address)
info=''' 地址:中国地质大学
         姓名:王自衡
         学号:2023110
         电话:133315

'''
print(info)
fp=open('xinxi.txt','w')
print(info,file=fp)
fp.close()


#判断
a='北京欢迎你'
b='上海欢迎你'
print('北京'in a)
print('上海'in a)
