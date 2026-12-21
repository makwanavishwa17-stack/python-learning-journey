# (def)
def display():
    print("WELCOME VISHWA")
display()

# (def) Parameters
def disp(name):
    print(f"name:{name}")
disp("VISHWA")

# (def) return value
def add(a, b):
    return a + b
result=add(10,10)
print(result)

# table
def print_table(num):
    for i in range(1,11):
        print(f"{num}x{i}={num*i}")

n=int(input("Enter number:"))
print_table(n)

# return V/S print()
def calculate_area(length, width):
    area = length * width
    return area
box_area = calculate_area(10, 10)
print(f"Box Area:{box_area}")

# EVEN ODD
def is_check(n):
    if(n % 2 == 0):
        return "EVEN"
    else:
        return "ODD"
num=int(input("Enter number to check EVEN or ODD:"))
result=is_check(num)
print(f"{num} is {result}")

# Default parameters
def disp(name="Vishwa"):
    return f"Hello,{name}"
print(disp("Rishita"))
print(disp())

# Calculate Bill
def calculate_bill(amount, tax=5):
    total=amount + (amount * tax / 100)
    return total
print(calculate_bill(50000,2))
print(calculate_bill(20000))

# Ex code
def get_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 75 and marks <= 89:
        return "A"
    elif marks >= 50 and marks <= 74:
        return "B"
    else:
        return "FAIL"
marks=int(input("Enter marks:"))
result=get_grade(marks)
print(f"Grade:{result}")

# Ex2 code
def print_number(limit):
    
    for i in range(1,limit+1):
        if i == 15:
            break
        if i % 3 == 0:
            continue
        print(i)
print_number(20)

