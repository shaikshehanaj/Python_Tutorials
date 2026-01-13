# Expense Tracker

expensesList = [] #list of expenses dictionaries

print('****Welcome to Expense Tracker****')

while True :
    print('====MENU====')
    print('1. Add expenses ')
    print('2. View all expenses ')
    print('3. View Total Spending ')
    print('4. Exit ')

    choice = int(input('Enter your choice: '))

    # Add expenses
    if (choice == 1):
        date = input('On which date you expensed: ')
        category = input('On which category you spent:(Food, Travel, Books, Fashion etc) ')
        description = input('Some more details about your product: ')
        amount = float(input('How amount you have spent: '))

        expenses = {
            'date' : date,
            'category' : category,
            'description' : description,
            'amount' : amount
        }

        expensesList.append(expenses)
        print('Done bro! Your expenses added successfully!')

    # View all expenses
    elif (choice == 2):
        if (len(expensesList) == 0):
            print('No Expenses Added! Shop more to view the expenses!')
        else :
            print('These are all your expenses -- ')
            count = 1
            for i in expensesList:
                print(f'Count Number {count} -> {i['date']}, {i['category']}, {i['description']}, {i['amount']}')
                count += 1

    # View Total spending
    elif (choice == 3):
        total = 0
        for i in expensesList:
            total = total + i['amount']
        print('\n Total Amount: ', total)

    # Exit
    elif (choice == 4):
        print('Thank you for using Expense Tracker System!')
        break

    else :
        print('Invalid Choice! Try Again..')
