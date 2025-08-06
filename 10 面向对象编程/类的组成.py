class Student():
    # 类属性：定义在类中，方法外的变量’‘’
    school = 'yongning'

    # 初始化方法
    def __init__(self, xm, age):  # xm age是方法的参数 是局部变量
        self.name = xm  # 实例是实例属性
        self.age = age
#定义在类中的函数称为方法，自带一个函数self
    def show(self):
        print(f'我叫{self.name}.今年{self.age}岁了')
#静态方法
@staticmethod
def sm():
    print('这是一个静态方法，不能调用示例属性')
sm()
#类方法

@classmethod
def cm(cls):
    print('这是一个类方法,不能使用实例属性')
#对象的调用
s=Student('wag',18)  #因为有2个形参
s.school='wag'
print(s.name,s.age,s.school)




