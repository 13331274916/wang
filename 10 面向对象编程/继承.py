class Person:#默认继承object
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def show(self):
        print(f'大家好，我叫:{self.name},我今年{self.age}岁了')

class Student(Person):
    def __init__(self,name,age,xuehao):
        super().__init__(name,age) #调用父类的初始化方法为name和age赋值
        self.xuehao=xuehao
class Doctor(Person):
    def __init__(self,name,age,danwei,zhiye):
        super().__init__(name,age)
        self.danwei=danwei
        self.zhiye=zhiye
s=Student('王自衡',32,'1001')
d=Doctor('我',32,'w','外科')
s.show()
d.show()




