#只关心方法
class Person():
    def eat(self):
        print('人吃五谷杂粮')
class Cat():
    def eat(self):
        print('猫喜欢吃鱼')
class Dog():
    def eat(self):
        print('狗吃骨头')
def fun(obj):
    obj.eat()
s1=Person()
s2=Cat()
s3=Dog()