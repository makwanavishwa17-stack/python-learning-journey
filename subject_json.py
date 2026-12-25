import json
def load_json():
    try:
        with open("subjects.json","r") as f:
            return json.load(f)
    except(FileNotFoundError,json.JSONDecodeError):
        return[]
        
def save_subjects(subjects):
    with open("subjects.json","w") as f:
        json.dump(subjects,f,indent=4)

def get_data(subjects):
    n=int(input("Enter how many students you want to add:"))
    for i in range(n):
        print(f"\nStudent {i+1}")
        name=input("Enter your name:")
        subject=input("Enter your favourite subject:")

        subjects.append({"name":name,"subject":subject})

def show_data(subjects):
    print("---SAVED DATA---")
    for i in subjects:
        print(f"{i['name']} - {i['subject']}")

def search(subjects):
    search=input("Enter Name:")
    found = False
    for i in subjects:
        if i["name"].lower() == search.lower():
            print(f"{i['name']}--{i['subject']}")
            found = True
    if not found:
        print("name not found")
    
def delete(subjects):
    delete=input("Enter name:")
    for i in subjects:
        if i["name"].lower() == delete.lower():
            subjects.remove(i)
            save_subjects(subjects)
            print("Deleted!")
            return
    print("Not Found!")

subjects=load_json()



get_data(subjects)
print("Saved Successfully!")

search(subjects)
delete(subjects)
show_data(subjects)
