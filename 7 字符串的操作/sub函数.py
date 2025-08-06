import re
pattern='黑客|破解|反爬'
s='我想学习python想破解一些VIP视频，Python可以实现无底线反爬吗'
new=re.sub(pattern,'xxx',s)
print(new)
#spilt分割
