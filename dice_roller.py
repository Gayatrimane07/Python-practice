import random

while True:
    input("Dice phenkne ke liye Enter dabao...")
    dice = random.randint(1, 6)
    print("Dice par aaya:", dice)

    again = input("Phir se? haan/na: ").lower()
    if again != "haan":
        break

print("Khel khatam")

