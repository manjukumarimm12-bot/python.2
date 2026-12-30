# Creating an employee.txt file

f = open("employee.txt", "w")


# Writing employee details

f.write("Employee ID: 101\n")
f.write("Employee Name: irfan\n")     
f.write("Department: Computer Science\n")
f.write("Salary: 25000\n")
f.close()
print("Employee details written successfully!")

# Opening the employee.txt file in read 

f = open("employee.txt", "r")
data = f.read()
print("Employee Details:")
print(data)
f.close()


# Opening the file in append 

f = open("employee.txt", "a")

# Adding another employee's details

f.write("\nEmployee ID: 102\n")
f.write("Employee Name: arsath\n")
f.write("Department: IT\n")
f.write("Salary: 30000\n")
f.close()
print("New employee details added successfully!")

# Counting the total number of words

f = open("employee.txt", "r")
data = f.read()
words = data.split()
count = len(words)
print("Total number of words:", count)
f.close()

# reding all line from the file

f = open("employee.txt", "r")
lines = f.readlines()
count = len(lines)
print("Total number of lines:", count)
f.close()

# Counting total number of characters

f = open("employee.txt", "r")
data = f.read()
count = len(data)
print("Total number of characters:", count)
f.close()


# Get a word from the user and check whether it is available in the file.

f = open("employee.txt", "r")
word = input("Enter a word: ")
data = f.read()
if word in data.split():
    print("Word is available in the file")
else:
    print("Word is not available in the file")
f.close()

  
  
  
  
  #oops 
   
class Student:
    def __init__(self):
        self.name = "manju"
        self.age = 22

    def display(self):
        print(self.name)
        print(self.age)
        
s1 = Student()
s1.display()










