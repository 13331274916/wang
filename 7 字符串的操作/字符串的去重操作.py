s='helloworldhelloworldhelloworld'
#字符串拼接not in
new_s=''
for item in s:
    if item not in new_s:
        new_s+=item #拼接操作
print(new_s)
#索引指定位置 not in
new_s=''
for i in range(len(s)):
    if s[i] not in new_s:
        new_s+=s[i]
print(new_s)
