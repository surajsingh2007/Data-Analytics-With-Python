print('Hello world')
print("I am enrolled for the data analyst.")
print(23)
#variables store data in a computer's memory. They are like containers that hold information. You can give them names and assign values to them.
a='This is my program'
b=12
c=12.2
d=True
print(a)
print(b)        
print(c)
print(d)
#this is a comment. It is used to explain the code and make it easier to understand. Comments are ignored by the computer and do not affect the program's execution.
#you can use comments to describe what your code does, why you wrote it a certain way
print("This is my first program")
print(19) #print number in python
a="Avinash"
print(type(a))
import this
print("this")
a=10
b=20
c=a+b
print(c)


myname="Avinash" #flat case (All the alphabets are in small letters)
print(myname)   
my_name="Avinash" #Snake case (There is a underscore between two words)
print(my_name) 
myNameIs = "Avinash" #Camel case (The second alphabet of the word always in upper case)
print(myNameIs)
MyName = "Avinash" #pascal case (Every first letter of the word is in capital letter)
print(MyName)


r1=87
print(r1)
r2=90
print(r2)
a = 1.9
print (type(a) )
a = 1020
print (type(a) )

# 1. Arithmetic Operators: These operators are used to perform basic mathematical operations like addition (+), subtraction (-), multiplication (*), division (/), modulus (%), exponentiation (**), and floor division (//).
a=10
b=5
print("Arithmetic Operators:")
print(a+b)  # 13 Addition
print(a-b)  # 7  Subtraction
print(a*b)  # 30 Multiplication
print(a/b)  # 3.333.... Division
print(a%b)  # 1  Modulus
print(a**b) # 3  Exponentiation
print(a//b) # 1000 Floor Division
print()

# 2. Comparison Operators: These operators are used to compare two values and return a boolean result (True or False). They include equal to (==), not equal to (!=), greater than (>), less than (<), greater than or equal to (>=), and less than or equal to (<=).
a=5
b=10
print("Comparison Operators:")  
print(a==b)  # False Equal to
print(a!=b)  # True Not equal to        
print(a>b)   # False Greater than
print(a<b)   # True Less than
print(a>=b)  # False Greater than or equal to
print(a<=b)  # True Less than or equal to

# 3. Logical Operators: These operators are used to combine multiple boolean expressions and return a boolean result. They include AND (and), OR (or), and NOT (not).
x=True
y=False
print("Logical Operators:")
print(x and y)  # False 
print(x or y)   # True 
print(not x)    # False 

# 4. Bitwise Operators: These operators are used to perform bitwise operations on binary numbers. They include AND (&), OR (|), XOR (^), NOT (~), left shift (<<), and right shift (>>).
a=6 # In binary: 0110
b=3 # In binary: 0011   
print("Bitwise Operators:")
print(a & b)  # 2  Bitwise AND (0100)   
print(a | b)  # 7  Bitwise OR (0111)
print(a ^ b)  # 5  Bitwise XOR (0101)
print(~a)     # -7 Bitwise NOT (1001 in two's complement)
print(a << 1) # 12 Bitwise left shift (1100)
print(a >> 1) # 3  Bitwise right shift (0011)
print()

# 5. Assignment Operators: These operators are used to assign values to variables. They include simple assignment (=), addition assignment (+=), subtraction assignment (-=), multiplication assignment (*=), division assignment (/=), modulus assignment (%=), exponentiation assignment (**=), and floor division assignment (//=).  
x=5
print("Assignment Operators:")
x += 3  # x = x + 3     
print(x)  # 8
x -= 2  # x = x - 2
print(x)  # 6
x *= 4  # x = x * 4
print(x)  # 24
x /= 6  # x = x / 6
print(x)  # 4.0
x %= 3  # x = x % 3
print(x)  # 1.0
x **= 2 # x = x ** 2
print(x)  # 1.0
x //= 1 # x = x // 1
print(x)  # 1.0 
print()

# 6. Membership Operators: These operators are used to check if a value is present in a sequence (like a list, tuple, or string). They include in and not in.
nums = [1, 2, 3, 4, 5]
print("Membership Operators:")  
print(3 in nums)  # True
print(10 not in nums)  # True
print(10 not in nums)  # True
print()

# 7. Identity Operators: These operators are used to compare the memory locations of two objects. They include is and is not.
a = [1, 2, 3]   
b = a            # b references the same list as a
c = [1, 2, 3]   # c is a different list with the same content
print("Identity Operators:")    
print(a is b)  # True  a and b reference the same object
print(a is c)  # False a and c reference different objects
print(a == c)  # True  a and c have the same content

# examples of bitwise operators
a=10 #binary: 1010
b=4 #binary: 0100
print(a & b)  # 0  Bitwise AND (0000)

print(a | b)  # 14 Bitwise OR (1110)        

print(a ^ b)  # 14 Bitwise XOR (1110)   

print(~a)     # -11 Bitwise NOT (0101 in two's complement)  

# 2Sequence
#b1 = String () it’s always start from quotes ‘ ‘, “ “ , ‘’’ ‘’’ ,
#b2 = List []
#b3 = tuple

my_class = complex(1,3)
print(type(my_class))

b1 = "Ajay"
print(type(b1))

b2 = [1,2,3,"Rahul"]
print(type(b2))

#rules for creating variable
my_list = [1,2,3,"You are performing well"]
print(my_list)

my_list.append(1)
print(my_list)

my_list.append(5)
print(my_list)

my_list.insert(3, 10)  # Insert 10 at index 3
print(my_list)
my_list.remove(10)  # Remove the first occurrence of 10
print(my_list)


#rules for creating variable
my_list = [1,2,3,"You are performing well"]
print(my_list)
# removing elements from list
my_list.remove(3) # Remove the first occurrence of 3
my_list.pop() # Remove and return the last item
del my_list[0] # Remove the item at index 0

my_list = [1,2,3,"You are performing well" ]
my_list.remove(3) # Remove the first occurrence of 3
print(my_list)

my_list = [1,2,3,"You are performing well" ]
my_list.pop() # Remove and return the last item
print(my_list)

my_list = [1,2,3,"You are performing well" ]
del my_list[2] # Remove the item at index 0
print(my_list)