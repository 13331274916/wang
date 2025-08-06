#选择结构（主程序是判断程序）
#单分支结构if通过缩进来框选结构
from tokenize import endpats
'''
num=eval(input('请输入您的中奖号码:'))
if num==987654:
    print('恭喜您中奖了！！！')
else:
    print('很抱歉，您未中奖')

print('------判断一个函数是否是奇函数------')
n=eval(input('请输入一个1~100以内的数字:'))
if n%2==1:
    print(n,'是一个奇函数')
else:
    print(n,'是一个偶函数')
'''
print('------请输入一个字符串------')
x=input('请输入一个字符串:')
if x:#在python中一切皆对象，每一个对象都有一个布尔值  非空为Ture
    print('x是一个非空字符串')
else:
    print('x是一个空字符串')

