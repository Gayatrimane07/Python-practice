from datetime import date

year = int(input("Janam ka saal, jaise 2005: "))
month = int(input("Mahina 1-12: "))
day = int(input("Din 1-31: "))

today = date.today()
birth = date(year, month, day)

age = today.year - birth.year

if (today.month, today.day) < (birth.month, birth.day):
    age -= 1

print("Tumhari umar:", age, "saal")