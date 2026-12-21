#Ex code
def apply_discount(price, discount=10):
    Formula= price - (price * discount / 100)
    return Formula
print(apply_discount(5000, 20))
print(apply_discount(5000))

# EX code
def morning_greets(name,message="Good Morning"):
    return f"{message}, {name}"
print(morning_greets("Vishwa"))
print(morning_greets("Vishwa", "Welcome Back"))

# Ex code
def rec_area(length,width):
    return length * width
def rec_parimeter(length,width):
    return 2 * (length + width)

length = int(input("Enter length:"))
width = int(input("Enter width:"))

print(rec_area(length, width))
print(rec_parimeter(length, width))

# Ex code
def add_bonus(salary, bonus=5000):
    return salary + bonus
new_salary=add_bonus(25000)
final_salary=new_salary+5000
print(f"Final Salary is {final_salary}")

# EX CODE
def calculate_bill(units, rate = 5):
    if units > 100:
        return units * rate + 50
    else:
        return units * rate
print(calculate_bill(500))
print(calculate_bill(500,40))

for i in range(1,5):
    print(i)

# keyword as argumet

def book_info(title, author, price):
    print(f"{title} book by {author} cost {price}")
book_info(title="c++", author="MS", price=500)

def order_food(item, quantity=1, city="Rajkot",price=120):
    print(f"I Ordered {quantity} {item} at {city} in cost {price}")
order_food(item="Burger",quantity=2)

def mobile(brand, ram, model):
    print(f"Brand:{brand}, RAM:{ram}, Model:{model}")
mobile(brand="Samsung",ram="8GB",model="S26")

# local and global variable

a = 10
def display():
    b=20
    print(a)
    print(b)
display()
print(f"Local:{a}")

# LIST Data Type
color = ["Red","Green","Blue"]
print(color)
color.append("Yellow")
print(color)
color.pop()
print(color)
print(len(color))
color.remove("Red")
print(color)
color[0]="PINK"
print(color)

# Tuple Data type

month = ("Jan","Feb","Mar")
print(len(month))

weekdays=("MON","TUES","WED")
print(weekdays[1])
print(len(weekdays))

# Dictionary Data type

book = {"name":"Python","Price":300}
print(book["name"])
book["Pages"]=250
print(book)
print(len(book))
print(list(book.items())[-2])
