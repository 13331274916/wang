class FatherA:
    def __init__(self,name):
        self.name=name

    @staticmethod
    def showA():
        print('父类A')
class FatherB:
    def __init__(self,age):
        self.age=age

    @staticmethod
    def showB():
        print('父类B')
class Son(FatherA,FatherB):
    def __init__(self,name,age,gender):
        FatherA.__init__(self,name)
        FatherB.__init__(self,age)
        self.gender=gender
son=Son('w',18,'男')
Son.showA()
Son.showB()






