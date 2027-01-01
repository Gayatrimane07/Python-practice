print("1. Celsius se Fahrenheit")
print("2. Fahrenheit se Celsius")

choice = input("select: ")
temp = float(input("Temperature dalo: "))

if choice == "1":
    result = (temp * 9/5) + 32
    print("Fahrenheit:", round(result, 2))
elif choice == "2":
    result = (temp - 32) * 5/9
    print("Celsius:", round(result, 2))
else:
    print("galat choice")