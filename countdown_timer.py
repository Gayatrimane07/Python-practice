import time

seconds = int(input("Kitne second ka timer: "))

while seconds > 0:
    print(seconds)
    time.sleep(1)
    seconds -= 1

print("Time khatam!")