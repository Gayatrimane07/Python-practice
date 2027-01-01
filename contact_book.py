import json
import os

FILE = "contacts.json"

if os.path.exists(FILE) and os.path.getsize(FILE) > 0:
    with open(FILE, "r") as f:
        contacts = json.load(f)
else:
    contacts = []

def save():
    with open(FILE, "w") as f:
        json.dump(contacts, f)

while True:
    print("\n1. Contact add karo")
    print("2. Contact dekho")
    print("3. Contact dhundo")
    print("4. Band karo")

    choice = input("select: ")

    if choice == "1":
        name = input("Naam: ")
        phone = input("Number: ")
        contacts.append({"name": name, "phone": phone})
        save()
        print("add ho gaya")

    elif choice == "2":
        for i, c in enumerate(contacts, 1):
            print(i, c["name"], "-", c["phone"])

    elif choice == "3":
        search = input("Kiska naam dhundna hai: ").lower()
        for c in contacts:
            if search in c["name"].lower():
                print(c["name"], "-", c["phone"])

    elif choice == "4":
        break
    else:
        print("galat choice")