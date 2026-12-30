
class Student:
    def __init__(self):
        self._name = "manju"
        self.age = 22

    def display(self):
        print("name", self._name)
        print("age", self.age)
        
s1 = Student()
s1.display()

 #Encapsulation
 
class Bank:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount

    def get_balance(self):
        return self.__balance

b1 = Bank(1000)
b1.deposit(500)
b1.withdraw(200)
print("Balance:", b1.get_balance())
    
#encup

class bank:
    def __init__(self):
        self.__name = "manju"
        self.age = 22

    def display(self):
        print(self.__name)
        print(self.age)

    def setter(self, name):
        self.__name = name

    def getter(self):
        return self.__name

A1 = bank()
A1.display()
A1.setter("Priya")
A1.getter()
A1.display() 

#examples
 
class Company:
    def __init__(self):
        self.__name = "Manju"
        self.age = 22

    def display(self):
        print("Name:", self.__name)
        print("Age:", self.age)

    def setter(self, name):
        self.__name = name

    def getter(self):
        return self.__name


# sub class

class Employee(Company):
  
    def __init__(self):
        super().__init__()
        self.company = "TCS"

    def company_details(self):
        print("Company:", self.company)

A1 = Employee()
A1.display()
A1.company_details()
A1.setter("Priya")
A1.getter()
A1.display()


