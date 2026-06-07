class A:
    def __init__(self, name): # __init__ -> constructor
        self.name = name #self -> refers to the current instance of the class. It is used to access the attributes and methods of the class. It is a convention to use self as the name of the first parameter of the __init__ method, but you can use any name you want.
    
    def show(self):
        print("Name:", self.name)
    
ob = A("John")
ob.show()

# Attributes and Methods

class Animal:
    name = "Lion" # class attribute
    def __init__(self, age): # instance attribute
        self.age = age

    def show(self): #instance method
        print("how are you?")
    @classmethod
    def hello(cls): # class method
        print("Hello, I am a", cls.name)
    @staticmethod
    def static():
        print("This is a static method.")


ob = Animal(12)
ob.show()
ob.static()
ob.hello()


#Inheritance

class Factory:
    a = "I am an attribute mentioned inside Factory"
    def __init__(self, name):
        self.name = name
    def show(self):
        print("Factory Name:", self.name)

class Car(Factory):
    def __init__(self, name, age):
        super().__init__(name)
        self.age= age
    def show(self):
        print("CAR AGE:", self.age)

ob1 = Factory("Toyota")
ob2 = Car("Honda", 5)

print(ob1.show())
print(ob2.show())

# Multiple Inheritance

class Animal:
    def __int__(self, name):
        pass
    # name1 = "Animal"

class Human:
    def __init__(self, name, age):
        pass
    # name2 = "Human"

class Robot(Human, Animal):
    name3 = "Charlie"

ob = Robot("Charlie", 30)


# print(ob.name1)
# print(ob.name2)
# print(ob.name3)


# Multilevel Inheritance

 