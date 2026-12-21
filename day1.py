# variables
name="Vishwa"
age=19
height=5.4
is_ready=True

# id()
print(id(name))
print(id(age))
print(id(height))
print(id(is_ready))

# type()
print(type(name))
print(type(age))
print(type(height))
print(type(is_ready))

# input()
Student_name=input("Enter your Name:")
print("Welcome",Student_name,"TO python day1")

#ERROR
#Age=input("Enter age:")
#print(Age+1) ERROR Occur Here!

name = str(input("Enter Your name:"))
study_hours = int(input("Enter Your daily Study Hours:"))
print(f"{name},You Study {study_hours*30}  in a month")

#Arithmetic operator

num1 = int(input("Enter number1:"))
num2 = int(input("Enter number2:"))
print(f"Division of {num1} and {num2} is:{num1 / num2}")
print(f"Floor Division of {num1} and {num2} is:{num1 // num2}")
print(f"Modulus of {num1} and {num2} is:{num1 % num2}")
print(f"{num1} power of 2 is:{num1**2}")

# Comparision Operator

print(num1==num2)
print(num1>num2)
print(num1<num2)
print(num1!=num2)
print(num1>=num2)
print(num1<=num2)

if num1 % 2 == 0:
    print(f"{num1} is Even")
else:
    print(f"{num1} is Odd")

#elif statement

age=int(input("Enter Your Age:"))

if age <= 13:
    print("Child")
elif age <= 20 and age >= 13:
    print("Teenager") 
elif age >= 20 and age <= 60:
    print("Young")
else:
    print("Old")

# For Loop

for i in range(5):
    print(i)

# For Loop Table

num=int(input("Enter number:"))

for i in range(1,11):
    print(f"{num} X {i} = {num*i}")

# While loop

count=1
while count <= 5:
    print(count)
    count += 1

# Break And Continue

for i in range(1,6):
    if i==2:
        continue
    if i==4:
        break
    print(i)

# Table Using While loop

num=int(input("Enter number:"))
i=1
while i <= 10:
    print(f"{num}X{i}={num*i}")
    i += 1
    
