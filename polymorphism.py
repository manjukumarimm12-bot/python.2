class Calculator:
    def calculator(self, a, b, c=10):
        print(a + b + c)

obj = Calculator()
obj.calculator(10, 20)

#method over reading
class Calculator:
    def calculator(self, a, b, c=10):
        print(a + b + c)

obj = Calculator()
obj.calculator(10, 20)

#method overring

class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

class Cat(Animal):
    def sound(self):
        print("Cat meows")


obj1 = Animal()
obj2 = Dog()
obj3 = Cat()

obj1.sound()
obj2.sound()
obj3.sound()


#abstractmethod

from abc import ABC, abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass

class Car(Vehicle):

    def start(self):
        print("Car starts with a key")

class Bike(Vehicle):

    def start(self):
        print("Bike starts with a button")


c = Car()
c.start()

b = Bike()
b.start()

#example

class Dog:
    def sound(self):
        print("Dog barks")

class Cat:
    def sound(self):
        print("Cat meows")

def animal_sound(obj):
    obj.sound()

animal_sound(Dog())
animal_sound(Cat())

#example 2

class Payment:
    def pay(self, amount):
        print("Processing payment...")
        
class Paytm(Payment):
    def pay(self, amount):
        print("Payment through Paytm: Rs.", amount)

class GooglePay(Payment):
    def pay(self, amount):
        print("Payment through Google Pay: Rs.", amount)


class PhonePe(Payment):
    def pay(self, amount):
        print("Payment through PhonePe: Rs.", amount)


p = Paytm()
p.pay(1000)

g = GooglePay()
g.pay(2000)

ph = PhonePe()
ph.pay(3000)
