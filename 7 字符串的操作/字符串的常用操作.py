#str.lower 将字符串全部转成小写字母，结果是一个新的字符串
s1='hello world'
#1.字符串大小写转化
print(s1.lower())
print(s1.upper())

#2.字符串的分割
e_mail='13333@163.com'
print('邮箱名:',e_mail.split('@')[0],'服务区域名:',e_mail.split('@')[1])
#3.统计子串中字母出现的个数
print('o在字符串中出现的次数',s1.count('o'))
#4.查找操作
print(s1.find('o'))
print(s1.index('o'))
#5.判断前缀和后缀的方法
print(s1.startswith('h'))
print('demo.py'.endswith('py'))
print('da.txt'.endswith('txt'))
#字符串的替换

print(s1.replace('o','你好',1))
#字符串在指定宽度居中
print(s1.center(20,'*'))
#
s='   helloworld  '
print(s.strip()) #去除字符串全部空格
print(s.lstrip()) #去除字符串左侧空格
print(s.rstrip()) #去除字符串右侧空格
#去除指定字符
print(s1.strip('dl')) #与顺序无关










