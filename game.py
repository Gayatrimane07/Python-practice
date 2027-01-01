import random
number=random.randint(1,100)
attempts=7
print("suggest a number between 1 to 100")
print("you have only 7 chances")

for i in range(attempts):
    guess=int(input("guess the number : "))
    if guess == number:
        print("right guess! you won..!")
        break
    elif guess<number:
        print("too low, think big number __:")
    else:
        print("too high, think smaller number__:")
else:
    print("chances over,right number is = ,",number)