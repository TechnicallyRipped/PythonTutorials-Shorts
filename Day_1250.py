

class Person():
    __slots__ = ['name','age']

    def __init__(self,name,age):
        self.name = name
        self.age = age

x = Person('Joe',40)

x.score = 100
print(x.score)