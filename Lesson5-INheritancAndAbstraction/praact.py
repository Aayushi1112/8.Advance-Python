from abc import ABC, abstractmethod

class Animal(ABC):             # Animal is now abstract
    def __init__(self, name, habitat):
        self.name    = name
        self.habitat = habitat

a = Animal("x", "y")       # ERROR — cannot instantiate abstract class
print(a.habitat)

class Dog(Animal):             # Dog is concrete — can be instantiated
    def __init__(self, name, habitat, breed):
        super().__init__(name, habitat)
        self.breed = breed