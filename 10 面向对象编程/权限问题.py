class Student():
    def __init__(self,name,age,gender):
        self._name=name #self._name受保护，只能本类和子类访问
        self.__age=age #表示私有的,只能类本身去使用
        self.gender=gender#普通实例
        def _fun(self):
            print('子类及其本身可以访问')
        def __fun(self):
            print('只能类本身去访问')
        def fun(self):
            print('普通实例属性，均可以使用')
s=Student('wang',18,'男')
print(s._name)
#print(s.__age)
print(s.gender)
#私有的示例属性和方法可以访问
print(s._Student__age)