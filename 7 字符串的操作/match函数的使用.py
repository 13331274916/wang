import re
pattern=r'\d\.\d+'
s='I study Python 3.13 every 2.11 day'
#match从开始位置匹配
match=re.match(pattern,s,re.I)
print(match)
s2='3.11 I study'
match2=re.match(pattern,s2,re.I)
print(match2)
#搜索第一个匹配值
search1=re.search(pattern,s,re.I)
print(search1)
#查找所有·
find=re.findall(pattern,s)
for i in find:
    print(i)
