import json
from datetime import datetime
file=open("expense_tracker.json","r")
allexpenses=json.load(file)
file.close()

def saveexpense():
    file=open("expense_tracker.json","w")
    json.dump(allexpenses,file)
    file.close()

def addexpenses():
    print("wanna add your expense")
    expensename=input('enter the name of your expense')
    amount=int(input("enter the amount"))
    description=input("enter desc of the expense")
    category=input("enter category")
    expense={
        "amount":amount,
        "expensename":expensename,
        "category":category,
        "description":description,
        "date":str(datetime.now())
        }
    allexpenses.append(expense)
    saveexpense()
    print("expense added")

def viewexpense():
    for i in allexpenses:
        print(i)

def totalspend():
    print("total money spended")
    total=0
    for i in allexpenses:
        total=total+i["amount"]
    print(total)
    print("total money spended")


def categorywise():
    print("view category wise spending")
    category=input("enter category to filter")
    total=0
    for i in allexpenses:
        if i["category"]==category:
            total=total+i["amount"]
    print("total expenditure on ",category)
    print("total money spent",total)

def deleteexpense():
    print("delete any of your expense")
    description=input("enter the description of your expense")
    for i in allexpenses:
        if i["description"]==description:
            allexpenses.remove(i)
            print("expense delted")
            saveexpense()
            print(allexpenses)



while True:
    print("enter 1 to Add expenses")
    print("enter 2 to view expenses")
    print("enter 3 to Total Spending")
    print("enter 4 to Category Spending")
    print("enter 5 to Delete Expense")
    print("enter 6 to Exit")

    choice=input('enter your choice')
    
    if choice=='1':
        addexpenses()
    elif choice=='2':
        viewexpense()
    elif choice=='3':
        totalspend()
    elif choice=='4':
        categorywise()
    elif choice=='5':
        deleteexpense()
    elif choice=='6':
        print("program exited")
        break
    
  
    
        
        
          
    
    
    
    
    
