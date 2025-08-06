#eval函数的使用，就是去掉字符串然后执行各种运算
s='3.14+3'
print(s,type(s))
x=eval(s)
print(float(x))
#eval通常与input（）函数同时使用，用来获取用户输入的数值类型
age=eval(input('请输入您的年龄:'))#字符串类型转化为int类型，相当于int(age)
print(age,type(age))

#身高
height=eval(input('请输入您的身高:'))
print(str(height)+'cm',type(height))

hello='北京欢迎你'
print(hello)
print(eval('hello'))


