# Project

FN="Vishwa.txt"
def create_file():
    try:
        with open(FN,"x") as f:
            pass
        print("File Created!")
    except FileExistsError:
        print("File is already exist")

def add_info():
    name=input("Enter Your Name:").strip()
    contact=input("Enter Your Contact Number:").strip()

    if name== "" or contact == "":
        print("Enter All Details")

    with open(FN,"a") as f:
        f.write(f"{name},{contact}\n")

def view_info():
    try:
        with open(FN,"r") as f:
            Contacts = f.readlines()
        if not Contacts:
            print("No details yet")
            return
        else:
            for i,line in enumerate(Contacts,start=1):
                if "," in line:
                    name, contact=line.strip().split(",")
                    print(f"{i}.{name}-{contact.strip(",")}")
                else:
                    print(f"{i}. {line}")
    except FileNotFoundError:
        print("File not found")
        create_file()

def search():
    search=input("Enter name:").strip().lower()
    found = False
    try:
        with open(FN,"r") as f:
            contacts = f.readlines()
        if not contacts:
            print("No data yet!")
            return
        else:
            for i, line in enumerate(contacts,start=1):
                if "," in line:
                    name, contact = line.strip().split(",")
                    print(f"{name},{contact}")
                    found = True
    except FileNotFoundError:
        print("File not found")

def delete():
    try:
        with open(FN,"r") as f:
            contactss = f.readlines()
        if not contactss:
            print("No contacts to delete")
            return
        for line in enumerate(contactss,start=1):
            if "," in line:
                name, contact=line.strip().split(",")
                print(f"{name}-{contact}")
            
        num = int(input("Enter number:".strip()))
        if num <= 1 <= len(contactss):
            removed=contactss.pop(num-1)
            with open(FN,"w") as f:
                f.writelines(contactss)
            print(f"Deleted:{removed.strip()}")
        else:
            print("Not found")
    except FileNotFoundError:
        print("File not found")


def main():
    create_file()
    while True:
        print("\n1. Add Details")
        print("2. View Deatils")
        print("3. Search")
        print("4. Delete")
        print("5. Exit")
        choice=input("Enter Choice(1-5):").strip()

        if choice == "1":
            add_info()
            break
        elif choice == "2":
            view_info()
            break
        elif choice == "3":
            search()
            break
        elif choice == "4":
            delete()
            break
        elif choice == "5":
            print("Bye")
            break
        else:
            print("Invalid choice")
main()
        