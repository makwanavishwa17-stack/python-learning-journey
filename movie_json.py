# Movie List 
import json
try:
    with open("movies.json","r") as f:
        movies = json.load(f)
except FileNotFoundError:
    movies = []

# Take data from user

name=input("Enter Your name:")
movie=input("Enter your Favourite Movie name")

movies.append({"name":name,"movie":movie})

with open("movies.json","w") as f:
    json.dump(movies,f,indent=4)

print("Saved!")

# View data

print("---Saved details---")
for p in movies:
    print(f"{p['name']} - {p['movie']}")