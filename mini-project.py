# Mini Self Learning Project

FILENAME = "contects.txt"
 
def create_file():
    try:
        with open(FILENAME,"x") as f:
            pass
        print("File Created Successfully")
    except FileExistsError:
        print("File is Already Exist")

def add_contact():
    Name = input("Enter your name:").strip()
    Contact = input("Enter your contact number:").strip()

    if Name == "" or Contact == "":
        print("Please enter all details")
    else:
        with open(FILENAME,"a") as f:
            f.write(f"{Name},{Contact}\n")
        print("File Writing Successful")

def view_contact():
    try:
        with open(FILENAME,"r") as f:
            Contacts = f.readlines()
        if not Contacts:
            print("NO Data yet!")
            return
        else:
            for i,line in enumerate(Contacts,start=1):
                name, contact= line.strip().split(",")
                print(f"{i}.{name}-{contact.strip(",")}")
    except FileNotFoundError:
        print("File not Found")
        create_file()

def search_contact():

    search=input("Enter name:").strip().lower()
    found = False
    try:
        with open(FILENAME,"r") as f:
            contacts = f.readlines()
            for line in contacts:
                name, contact = line.strip().split(",")
                if search in name.strip().lower():
                    print(f"{name}-{contact}")
                    found = True
                else:
                    print("Name Not Found")
    except FileNotFoundError:
        print("File not found")

def main():
    create_file()
    while True:
        print("\n1. Add Data")
        print("2. View Data")
        print("3. Search Data")
        print("4. Exit")
        choice=input("Enter Choice(1-5):").strip()

        if choice == "1":
            add_contact()
            break
        elif choice == "2":
            view_contact()
            break
        elif choice == "3":
            search_contact()
            break
        elif choice == "4":
            print("Exit")
            break
        else:
            print("Invalid Choice")
main()