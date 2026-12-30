# single inheritance
class Father:
    def house(self):
        print("Father has a house")
class Son(Father):
    def bike(self):
        print("Son has a bike")
        
obj = Son()
obj.house()
obj.bike()


# multiple

class Father:
    def house(self):
        print("Father has a house")
  
class Mother:
    def car(self):
        print("Mother has a car")

class Son(Father, Mother):
    def bike(self):
        print("Son has a bike")
obj = Son()
obj.house()
obj.car()
obj.bike()


# multilevel 

class Grandfather:
    def house(self):
        print("Grandfather has a house")
class Father(Grandfather):
    def car(self):
        print("Father has a car")
class Son(Father):
    def bike(self):
        print("Son has a bike")
obj = Son()
obj.house()
obj.car()
obj.bike()