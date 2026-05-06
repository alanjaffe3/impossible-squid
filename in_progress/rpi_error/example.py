class Dog:
    def __init__(self, name):
        self.name = name
        
    def bark(self):
        print(f"{self.name} says: Woof!")

    def eat(self):
        print(f"{self.name} is eating.")

my_dog = Dog("Buddy")
my_dog.bark()
my_dog.eat()

