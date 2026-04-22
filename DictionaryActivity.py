student = {
    "name": "Ericka",
    "age": 20,
    "course": "IT"
}

print(student["name"])
student = {"name": "Ericka", "age": 20}

student["grade"] = 95
student["age"] = 21

print(student)
car = {"brand": "Toyota", "model": "Corolla", "year": 2020}

for key, value in car.items():
    print(key, ":", value)
    
    phonebook = {
    "nash": "09123456789",
    "ericka": "09987654321",
    "bebu": "09112223333"
}

name = input("Search name: ").lower()

number = phonebook.get(name)

if number:
    print("Contact number:", number)
else:
    print("No record found")
