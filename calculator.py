def add (a,b):
    return(a+b)
def substract(a,b):
    return (a-b)
def multiply(a,b):
    return(a*b)
def divide(a,b):
    if(b==0):
        return("Error : cannot divide bye 0")
    return(a/b)
print("Simple Calculator")
print("1.Add")
print("2.Substract")
print("3.Multiply")
print("4.Divide")

choice=input("add choice(1-4):")
num1=float(input("1st number:"))
num2=float(input("2nd number:"))

if choice=="1":
    print("Answer:",add(num1,num2))
elif choice=="2":
    print("Answer:",substract(num1,num2))
elif choice=="3":
    print("Answer:",multiply(num1,num2))
elif choice=="4":
    print("Answer:",divide (num1,num2))
else:
    print("Wrong choice")
