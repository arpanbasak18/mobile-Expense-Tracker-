#expense Tracker project
expenses = [] #list of expenses in the form of dictionaries
print ("welcome to expense Tracker : ")

while True:
    print("=====MENU=====")
    print("1. add expense")
    print("2. view all expenses")
    print("3. view total expenses")
    print("4. exit ")

    choice = int(input("enter your choice please : "))

    # ADD EXPENSES
    if choice == 1:
        dates = input("enter the date of expenses  : ")
        categorty = input("enter the type or category of expenses : (e.g . food , clothes, sneakers, Travel, etc) ")
        description = input("enter the something about your expenses :  ")
        amount = float(input("enter the amount of expenses : "))

        expense = {
            "date": dates,
            "category": categorty,
            "description": description,
            "amount": amount
        }
        expenses.append(expense)
        print("\n expenses added successfully sir ! ")

    # view all expenses
    elif choice == 2:
        if len(expenses) == 0:
            print("no expenses found sir !")
        else:
            print(" \n\n all expenses : ")
            count = 1
            for allexpense in expenses:
                print(f"{count}. Date: {allexpense['date']}, Category: {allexpense['category']}, Description: {allexpense['description']}, Amount: {allexpense['amount']}")
                count += 1

    # view total spending
    elif choice == 3:
        total = 0
        for allexpense in expenses:
            total += allexpense['amount']
        print(f"\n total expenses : {total}")

    elif choice == 4:
        print("thank you sir to use expense tracker  !")
        break
    else:
        print("invalid choice sir! please try again !")
        
        

   # if(choice == 2):
   # if(choice == 3):
    #if(choice == 4):