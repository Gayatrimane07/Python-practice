weight = float(input("Wazan kg me: "))
height = float(input("Height meter me, jaise 1.6: "))

bmi = weight / (height * height)
print("Tumhara BMI:", round(bmi, 2))

if bmi < 18.5:
    print("Underweight")
elif bmi < 25:
    print("Normal")
elif bmi < 30:
    print("Overweight")
else:
    print("Obese")