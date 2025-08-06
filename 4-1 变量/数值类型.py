num1=987   #整数类型
num2=0b101011  #表示整数使用二进制表示
num3=0o765     #使用八进制表示
num4=0x87A  #使用16进制表示
print(num1)
print(num2)
print(num3)
print(num4)

#显式类型
a='987'
b=int(a)
print(type(a))
print(type(b))

#浮点数的转换
x=10
y=3
z=x/y
print('z的值为:'+str(z))
print('z的字符类型为:',type(z))
#将float（z）转化为整数类型
print(int(z))
