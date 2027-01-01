import random 
import string
length=int(input("how much lengthy password want:"))
chars=string.ascii_letters+string.digits+"!@#$%"
password=""
for i in range(length):
    password+=random.choice(chars)
    
print("password",password)