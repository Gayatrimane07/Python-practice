import json
import os
FILE="expenses.json"
if os.path.exists(FILE) and os.path.getsize(FILE)>0:
    with open (FILE,"r")as f:
        expenses=json.load(f)
else:
    expenses=[]
def save():
    with open (FILE,"w")as f:
        json.dump(expenses,f)
        
while True:
    print("\n1.add spend")
    print("2.see spendings")
    print("3.watch total")
    print("4.close")
    
    choice=input("select")
    
    if choice=="1":
        name=input("on which spends :")
        amount=float(input("how many rupees:"))
        expenses.append({"name":name,"amount":amount})
        save()
        print("added")
    elif choice=="2":
        for i ,e in enumerate(expenses,1):
            print(i,e["name"]," ",e["amount"])
            
    elif choice=="3":
        total =sum(e["amount"]for e in expenses)
        print("total kharcha",total)
        
    elif choice=="4":
        break 
    else:
        print("wrong choice")
        
            