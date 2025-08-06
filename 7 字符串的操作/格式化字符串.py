#占位符形式
'''
%s  字符串格式
%d  十进制整数格式
%f  浮点数格式
'''
name='马冬梅'
age=18
score=95.5
print('姓名:%s  年龄:%d  成绩：%.2f' %(name,age,score))
#f-string
print(f'姓名：{name},年龄:{age},成绩:{score}')
