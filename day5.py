# File Handling

# For Writing
with open("demo.txt","w") as f:
    f.write("Hello Vishwa, Good Morning")

# For Reading
with open("demo.txt","r") as f:
    data = f.read()
    print(data)

# For appending
with open("demo.txt","a") as f:
    f.write(" How is your morning?\n")

# For Reading again
with open("demo.txt","r") as f:
    abc = f.read()
    print(abc)

#For writing notes dynamically
notes = input("Enter notes:")

with open("demo.txt","a") as f:
    f.write(notes + "\n")

with open("demo.txt","r") as f:
    data = f.readlines()
    print(data)

    for d in data:
        print(d.strip())

# File Handling with try / exception

with open("demo1.txt","w") as f:
    f.write("Hello Vishwa")

filename = input("Enter filename to read:")

try:
    with open(filename,"r") as f:
        lines = f.readlines()
        for line in lines:
            print(line.strip())
except FileNotFoundError:
    print("Error: This file is not exist! Please check the name")