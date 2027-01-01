import json
import os
FILE="tasks.json"

if os.path.exists(FILE)and os.path.getsize(FILE)>0:
    with open(FILE,"r")as f:
        tasks=json.load(f)
else:
    tasks=[]
    
def save():
    with open(FILE,"w")as f:
           json.dump(tasks,f)
           
while True:
    print("\n1.add task")
    print("2.see task")
    print("3.mark as task done")
    print("4.delete task")
    print("5.close")
    
    choice=input("select")    
    
    if choice=="1":
        name=input("write task : ")
        tasks.append({"name": name,"done":False})
        save()
        print("task added")
        
    elif choice=="2":
        if not tasks:
            print("no task")
        for i,t in enumerate(tasks,1):
            status="Done" if t["done"]else"pending"
            print(i,t["name"],"_",status)
        
    elif choice=="3":
        num=int(input("which no is done:"))
        if(1<=num<=len(tasks)):
            tasks[num-1]["done"]=True 
            save()
            print("done is marked")
        else:
            print("wrong number")
            
    elif choice=="4":
        num=int(input("which no want to delete"))
        if 1<=num<=len(tasks):
            tasks.pop(num-1)
            save()
            print("deleted")
        else:
            print("wrong number")
    elif choice=="5":
        break
    else:
        print("wrong choice")