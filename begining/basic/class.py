class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def greet(self):
        return f"hello,my name is (self>name) and I am (self.age) years old."
    
person1 = Person("Alice",30)
person2 = Person("Prabesh",35)

print(person2.name)
print(person2.age)
