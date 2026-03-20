

from itertools import repeat
import time

timestamp = time.strftime(" %H:%M:%S")
print(timestamp)
timestamp = int(time.strftime('%H'))
print(timestamp)
timestamp = int(time.strftime('%M'))
print(timestamp)
timestamp = int(time.strftime('%S'))
print(timestamp)


#if statement
x = 10
if x > 5:
    print("x is greater than 5")
    
    
#if-else statement
age = 16
if age >= 18:
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")
    
    
    #if-elif-else statement
    marks = 85
if marks >= 90:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
elif marks >= 70:
    print("Grade C")
    
    #nested if statement
    #lecture 3 content


#nested if statement
num = 12
if num > 0:
    if num % 2 == 0:
        print("The number is positive and even.")
    else:
        print("The number is positive and odd.")
else:
    print("The number is Negative.")

#short hand if statement
x = 20
if x > 10: print("x is greater than 10")

#short hand if else (ternary operator)
a,b= 5,10
print("a is greater than b") if a > b else print("b is greater than a")



num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operation = input("Enter operation (+, -, *, /): ")
if operation == '+':
   
    print("result: ", num1 + num2)
elif operation == '-':
    print("result: ", num1 - num2)
elif operation == '*':
    print("result: ", num1 * num2)
elif operation == '/':
    if num2 != 0:
        print("result: ", num1 / num2)
    else:
        print("Error: Division by zero is not allowed.")

else:
    print("Invalid operation")    
    
    
#write code for shopping essential list using if-else statement
item = input("Enter the item you want to buy: ")
if item == "milk":
    print("You have added milk to your shopping list.")
elif item == "bread":
    print("You have added bread to your shopping list.")
elif item == "eggs":
    print("You have added eggs to your shopping list.")
else:
    print("Sorry, we do not have that item in our store.")
    
    
    #weather suggestion using if-else statement
    weather = input("Enter the current weather (sunny, rainy, snowy): ")
if weather == "sunny":
    print("It's a great day for a picnic!")
elif weather == "rainy":
    print("Don't forget to take an umbrella!")
elif weather == "snowy":
    print("Stay warm and drive safely!")
else:
    print("Invalid weather input.")
    
    #traffic light system using if-else statement
traffic_light = input("Enter the traffic light color (red, yellow, green): ")
if traffic_light == "red":
    print("Stop")
elif traffic_light == "yellow":
    print("Get ready to go")
elif traffic_light == "green":
    print("Go")
else:
    print("Invalid traffic light color.")
 
 
 #for loop example   
for i in range(11):
    print("hello world", i)
    
    #while loop example
count = 0
while count < 5:
    print("hello world:", count)
    count += 1
    
    
    #break m:- exit loop immediately
    
    #continue - skip the current iteration and move to the next one
    
    #pass - used as a placeholder for code that will be implemented later(do nothing)
    
    
    #nested loops - a loop inside another loop
    
    #summary
    # for loop - repeat over a sequence of items
    # while loop - repeat as long as a condition is true
    # break,continue,pass - control the flow of loops
    # nested loops - a loop inside another loop
    
    
    
    #questions 
     
     #print numbers from 1 to 10 using for loop
for i in range(1, 11):
    print(i)
    
    #print numbers from 10 down to 1 using while loop
count = 10
while count > 0:
    print(count)
    count -= 1
    #print the multiplication table of 5 using for loop
num = 5
for i in range(1, 11):
    print(num, "x", i, "=", num * i)


#write a program that prints only even numbers from 1 to 20 using for loop
for i in range(1, 21):
    if i % 2 == 0:
        print(i)
        
 #print a pattern using nested loops
for i in range(1, 6):
    for j in range(1, i + 1):
        print("*", end="")
    print()
    
    
#print the multiplication table of 15 using for loop
num = 15
for i in range(1, 11):
    print(num, "x", i, "=", num * i)
    
    #PANDAS - data manipulation and analysis library in Python
    #data frame - the structured data structure in PANDAS
    #create data frame
    
import pandas as pd
df = pd.DataFrame([1,2,3],columns=['column_name'])
print(df)


import pandas as pd
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['New York', 'Los Angeles', 'Chicago']
}
df = pd.DataFrame(data)
print(df)

import pandas as pd


abc = {
    'name' : ['abhishek', 'Arti', 'Anushka', 'Kushagra'],
    'age' : [16,18,15,26],
    'salary' : [10000, 15000, 20000, 14000]
}
df = pd.DataFrame(abc)
print(df)


df.shape  # to get the number of rows and columns in the data frame
df.columns  # to get the column names of the data 
df.rename(columns = {'name':'Name', 'age':'Age', 'salary':'Salary'}, inplace = True)  # to rename the columns of the data frame
print(df)

#create a co.where you have name, employee id,age,sallary, Doj,min=15 rows
import pandas as pd
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve', 'Frank', 'Grace', 'Heidi', 'Ivan', 'Judy', 'Karl', 'Leo', 'Mallory', 'Nina', 'Oscar'],
    'Employee ID': [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115],
    'Age': [25, 30, 35, 28, 22, 40, 32, 27, 29, 31, 26, 33, 24, 38, 36],
    'Salary': [50000, 60000, 55000, 52000, 48000, 75000, 62000, 58000, 61000, 59000, 53000, 64000, 49000,  1000,70000],
    'Doj': ['2020-01-15', '2019-03-10', '2018-07-20', '2021-05-25', '2020-11-30', '2017-09-05', '2019-12-01', '2020-02-18', 
            '2018-10-10', '2021-01-05', '2019-06-15', '2020-08-20', '2018-04-30', '2017-11-25', '2021-03-12']
}
df = pd.DataFrame(data)
print(df)

 #save and load the data frame using to_csv and read_csv functions
df.to_csv('employee_data.csv', index=False)  # save the data frame to a CSV file
loaded_df = pd.read_csv('employee_data.csv')  # load the data frame from the CSV file
print(loaded_df)

#add a new column to the data frame
df['Department'] = ['HR', 'Finance', 'IT', 'Marketing', 'Sales', 'Operations', 'HR', 'Finance', 'IT', 'Marketing', 'Sales', 'Operations', 'HR', 'Finance', 'IT']
print(df)


#create a data frame with 5 columns and 10 rows using random data
import pandas as pd
import numpy as np
data = {
    'Column1': np.random.randint(1, 100, 10),
    'Column2': np.random.rand(10),
    'Column3': np.random.choice(['A', 'B', 'C', 'D'], 10),
    'Column4': np.random.normal(0, 1, 10),
    'Column5': np.random.uniform(0, 1, 10)
}
df = pd.DataFrame(data)
print(df)