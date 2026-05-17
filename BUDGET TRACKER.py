allexpenses=[]
def addexpense():
    print("Add your new expense")
    while True:
        amount=int(input("enter total amount of expense"))
        category=input("enter the category of expense")
        description=input("Add description of the category")
        expense={
            "amount":amount,
            "category":category,
            "description":description
             }
        allexpenses.append(expense)
        print("new expense added successfully",allexpenses)
        choice=input("would you like to add more??")
        
        if choice.lower() != "yes":
            break


def viewexpense():
    print("view any expense of your choice")
    category=input("enter category to view")
    found=False
    for i in allexpenses:
        if i['category']==category:
            print(i)
            print("expense found")
            found=True
    if found==False:
        print("Book not founded")
        found=False

def totalspend():
    print("know your total spending")
    total=0
    for j in allexpenses:
        total+=j["amount"]
        
    print("total amount spent",total)


def categorywisespend():
    print("wanna know spending categorywise?")
    category=input("enter the category")
    total=0
    found=False
    for k in allexpenses:
        if k["category"]==category:
            total+=k["amount"]
            found=True
    if found==True:
        print("total amount of",category,"=",total)

    else:

        print("category not finded")

def deleteexpense():
    print("delete any of your expense ")
    desc=input("enter your expenses description")
    found=False
    for l in allexpenses:
        if l["description"]==desc:
            allexpenses.remove(l)
            print("expense deleted")
            found=True
    if found==False:
        print("description not founded")

while True:
    print("\n","press 1 to add expense")
    print("\n","press 2 to view expense")
    print("\n","press 3 to check totalspend")
    print("\n","press 4 to delete expend")
    print("\n","press 5 to check current expenses")
    print("\n","press 6 to check categorywise spend")
    print("\n","press 7 to exit program")

    choice = input("enter your choice ")
    if choice=="1": 
        addexpense()
    elif choice=="2":
        viewexpense()
    elif choice=="3":
        totalspend()
    elif choice=="4":
        deleteexpense()
    elif choice=="7":
        print("program exited")
        break
    elif choice=="5":
        print(allexpenses)
    elif choice=="6":
        categorywisespend()
    else:
        print("invalid choice")

    

        
        
    
        
