
# Sets
SET={1,1,"Vishwa","Vishwa"}
print(SET)
SET.add("RISHITA")
SET.remove("Vishwa")
print(len(SET))
print(SET)

# EX set
fruits={"Apple","Mango","Banana","Apple","Apple"}
fruits.add("Orange")
fruits.remove("Mango")
print(len(fruits))
print(fruits)

age=input("Enter age:")
print(type(age))

def name(nm):
    print(f"name is{nm}")
name=print(name("vishwa"))
print(name)

# Ex code
name=["Vishwa","Rishita","Naitika","Tulsi","Vishwa"]


def show_unique(student_list,title="Student_List"):
    unique_names=set(student_list)
    print(title,":",unique_names)
    return len(unique_names)
total=show_unique(name, title="Final Title")
print(total)

# Another Ex
list1=[12,12,4,56,12,87]

def check_marks(score_list, label="class marks"):
    unique_list=set(score_list)
    print(label,":",unique_list)
    return max(unique_list)

top_score=check_marks(list1, label="Final score")
print(top_score)

# string data type

title="  Hello Python "
clean_text=title.strip()

print(clean_text.upper())
print(clean_text.replace("Python","Vishwa"))
print(clean_text.split())

# try / except

try:
    number1=int(input("Enter number1:"))
    print(100/number1)
except ValueError:
    print("Enter digit not a letter")
except ZeroDivisionError:
    print("Oops Division by zero is not allowed")

# Ex code

try:
    age=int(input("Enter Age:"))

except ValueError:
    print("Enter only digits not letter")
else:
    print("Your age is", age)
finally:
    print("Thank you for supporting us")

# Ex2 code

friends=["vishwa","rishita","naitika"]
try:
    index=int(input("Enter index"))
    person=friends[index]
except IndexError:
    print("Fixed range 0 or 1 or 2")
except ValueError:
    print("Enter Digit not letter")
else:
    print("YOU CHOOSE:",person)
finally:
    print("Check Completed!")

# Ex3 code

try:
    mobile=input("Enter Your mobile no:")
    int(mobile)

except ValueError:
    print("Enter only Digits letters are not allowed")

else:
     if len(mobile) == 10:
        print("Your number is:",mobile)
     else:
        print("Enter 10 digit")

finally:
    print("Your number is registered")


# Ex 4 code

try:
    password=input("Enter your password:")
    confirm=input("Enter confirm password:")
    int(password)
    int(confirm)
except ValueError:
    print("Enter only digits not letter or special characters")
else:
    if len(password) >= 6:
        if password == confirm:
            print("Password match successfully")
        else:
            print("Password do not match")
    else:
        print("Password Must be 6 digit")
finally:
    print("Security Check done!")