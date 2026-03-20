#data type in python

a = 5
print(a)
print(type(a))

#float
b = 5.0
print(b)
print(type(b))

#string
c = "Hello, World!"
print(c)
print(type(c))

#boolean
d = True
print(d)
print(type(d))
#list
e = [1, 2, 3, 4, 5]
print(e)
print(type(e))
#tuple  are not changeable and strart from( and end with )
f = (1, 2, 3, 4, 5)
print(f)
print(type(f))

#tuple oprations
a=(1,2)
b=(10,20)
print(a+b) #concatenation
print(a*4) #repetition


#dictionary
g = {"name": "John", "age": 30, "city": "New York"}
print(g)
print(type(g))
#set
h = {1, 2, 3, 4, 5}
print(h)
print(type(h))
#complex
i = 1 + 2j
print(i)
print(type(i))
#sequence always start from quote and end with quote
j = range(1, 10)
print(j)
print(type(j))

#rules for creating variable
#1. variable name must start with a letter or underscore
#2. variable name can only contain letters, numbers, and underscores
#3. variable name cannot be a reserved keyword
#4. variable name cannot start with a number
my_list = [1, 2, 3, 4, 5,"you are not performing well in python"]
print(my_list)

my_list.append("but you can do better") #add element at the end of the list
print(my_list)

my_list.insert(0, 7) #insert element at the specified index
print(my_list)

my_list.remove(2)#remove by element
print(my_list)

my_list.pop() #removes the last element of the list
print(my_list)

my_list = [1, 35, 65,"you are not performing well in python"]
del my_list[2] #remove by index 
print(my_list)

my_list = [1, 35, 65,"you are not performing well in python"]
print(len(my_list)) #length of the list

my_list = [1, 35, 65, 56]
print(max(my_list)) #maximum element in the list
print(min(my_list)) #minimum element in the list

#dictionary: are used to store the multiple values in the single variable in key:value pair
s={"Name":"Rachit","Age":21,"College":"ABC"} 
print(s["Name"])
my_dict={"Name":"Rachit","Age":21,"College":"ABC"} 
print(my_dict["College"])

my_sets={1,2,3,4,5,"Rachit","Vashnavi"}
print(type(my_sets))

age = int(input("Enter your age: "))
if(age>=18):
             print("you can vote")
else:
             print("you can not vote")
             
             
age = int(input("Enter your age: "))
if age >= 18:
    print("You are eligible to vote ")
elif age > 0 and age < 18:
    print("You are not eligible to vote ")
else:
    print("Invalid age ") 
    
    
    a=("its a rainy day\n lets go out") #\n is used to print the next line
print(a)

a=("its a rainy day\t lets go out") #\t is used for space
print(a)

a=("its a rainy day      lets go out") #for length of the string
print(len(a)) 

a=("its a rainy day      lets go out")
print(a.find("rainy")) #find the index of the first occurrence of the substring

a=("its a rainy day    you are a bad man") #slicing of the string 
print(a[6:-11]) #print the string from index 6 to index -11

a=("its a rainy day    you are a bad man")#membership string
print("a" in 'rainy') #membership operator is used to check if the substring is present in the string or not

a=("its a rainy day    you are a bad man") #capitalize the first letter of the string
print(a.capitalize())

a=("its a rainy day    you are a bad man") #title case the first letter of each word in the string
print(a.title())

a=("its a rainy day you are a bad man") #strips the whitespace from the beginning and end of the string
print(a.strip())

a=("'hello world'" )#strip the single quotes from the string
print(a.strip())

a=("its a rainy day    you are a bad man")#replace string
print(a.replace("bad","good")) #replace the substring "bad" with "good" in the string

a=("its a rainy day    you are a bad man")#find string
print(a.find("r"))  

a=("its a rainy day    you are a bad man") #if the character is not in the sentence it will show -1
print(a.find("z"))

a=("its a rainy day    you are a bad man")#count string
print(a.count("a")) #count the number of occurrences of the substring in the string

a=("its a rainy day    you are a bad man")
print(a.startswith("its")) #check if the string starts with the specified substring
print(a.endswith("man")) #check if the string ends with the specified substring

you="you are a person of aura" #split seperate words from a sentence
me=you.split()  
print(me)


import sys
a=[]
for i in range(10):
        a.append(i)
print(f"length : {len(a)}, size : {sys.getsizeof(a)} bytes")