import random

d={i :random.randint(1,100) for i in range(1,5)}
print(d)
#使用映射
lst=[1001,1002,1003]
lst1=['尘世','q','l']
d={key:value for key,value in zip(lst,lst1)}
print(d)