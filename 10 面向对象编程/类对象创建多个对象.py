class Student():
    # 类属性：定义在类中，方法外的变量’‘’
    school = 'yongning'

    # 初始化方法
    def __init__(self, xm, age):  # xm age是方法的参数 是局部变量
        self.name = xm  # 实例是实例属性
        self.age = age
s1=Student()
s2=Student()
s3=Student()
s1.school='yongning'

