#user input

name = input('enter your name: ')   # once this is run, type anything in the box
print(name)
print(type(name))

text = input('Enter some text    ->')    # Pass any text
print(text.upper())
print(text.title())
print(text.find('e'))
print(text.count('e'))
print(text.replace('e','z'))
print(len(text))

#Type casting
a = '2'
b = '3'
print(a, type(a))
print(b, type(b))
print('Addition = ', a+b)   # because this is string + string, the output will be simple concatenation of the digits i.e. output will be 23 instead of 5

print()                     # Leaves a blank space in output

a = int(a)
b = int(b)
print(a, type(a))          # here you'll get output as int
print(b, type(b))           # here you'll get output as int
print('Addition = ', a+b)


#list
courses = ['ba', 'bcom', 'bsc', 'ma', 'mcom', 'msc']
print(type(courses))  
print(courses[0:2])
print(courses[-3:])       # print from thirdlast  to last (including last)

courses.append('BE')     #use append to append an element to our list
print(courses)

#list within a list
new = ['11th', '12th']   # Defining a new list
courses.append(new)      # Appending new list to the old list
print(courses)           # Note that the list itself got inserted into the list. That list constitutes one element and not two. 

#create list using append and for loop
cubes = []                # define a blank list
for i in range(5):        # what range(5) gives. In short, it returns numbers upto 5. 
  cubes.append(i ** 3)
print(cubes)

#tuple

courses = ('ba', 'bcom', 'bsc')
print(courses)
print(type(courses)) 


for id, item in enumerate(courses):    # enumerate() returns index along with main data. Hence you need two variables at the left (id, item). These names could be any. 
  print(id, item)

# check whether an element is in the tuple

fruits = ('apple','mango')
print('mango' in fruits)     # return True if 'mango' is part of fruits else False. Thanks to 'IN', it comes handy many times in the real world programs. 
print('mangoes' in fruits)

#Dictionary

company = {
  "name": "Tesla",              # this is called dictionary iteam. This dictionary has 3 items. 
  "founder": 'Elon Musk',
  "established": 2003
}
print(company)

company['location'] = 'US'        #add new item in dictionary
print(company)

company.pop('location')    # use pop function and pass key
print(company)

#set

thisset = {"apple", "banana", "cherry"}
print(thisset)

thisset.add("orange")        #adding element
print(thisset)

tropical = {"pineapple", "mango", "papaya"}
thisset.update(tropical)             #add elemnets from tropical
print(thisset)

#Functions
def hi(name):    
    message = "Hi "+name  
    return message  

name = input("Enter the name:")    
print(hi(name))

#if elif else
marks = int(input("Enter the marks? "))  

if marks > 85 and marks <= 100:  
   print("Congrats ! you scored grade A ...")  
elif marks > 60 and marks <= 85:  
   print("You scored grade B + ...")  
elif marks > 40 and marks <= 60:  
   print("You scored grade B ...")  
elif (marks > 30 and marks <= 40):  
   print("You scored grade C ...")  
else:  
   print("Sorry you are fail !!")  

#for loop
courses = ['ba', 'bcom', 'bsc', 'be']
for id, item in enumerate(courses):
  print(id, item)

num = [10,30,23,43,65,12]       #this will give the addition of list
sum = 0  
for i in num:  
    sum = sum + i               # or we can write sum += i
print("The sum is:",sum)  

#while loop

while True:
    name = input('Input name: ')
    if name == 'stop':
        print("Your name is:", name)
    break

#class and objects

class Employee:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    
    def details(self):
        print("Employee Name: ",  self.name)
        print("Employee Age: ", self.age)
 

emp1 = Employee("John", 26)         # creating object named emp1  --> the arguments are passed to init() automatically, and emp1 automatically gets name and age properties as passed
emp2 = Employee("Jane", 24)         # creating object named emp2  --> here also the arguments are passed to inti() without explicit calling

emp1.details()
emp2.details()

#mathematical modules 

import math

math.sqrt(16)
print(math.sqrt(16))

math.log10(100)
print(math.log10(100))

from datetime import date

today = date.today()
print(today)

from datetime import datetime
print(datetime.now()) 