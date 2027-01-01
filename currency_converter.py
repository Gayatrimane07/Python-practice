print("1. Rupee se Dollar")
print("2. Dollar se Rupee")

choice = input("select: ")
amount = float(input("Amount dalo: "))

if choice == "1":
    print("Dollar:", round(amount / 83, 2))
elif choice == "2":
    print("Rupee:", round(amount * 83, 2))
else:
    print("galat choice")