#Expenses categories
Expenses = {
    "FOOD": [],
    "UTILITIES": [],
    "ENTERTAINMENT": [],
    "TRANSPORTATION": [],
    "Healthcare": []
}

#function to add expenses
def add_expenses(category, amount):
    #if the category user entered is in Expense dict then add the amount
    if category in Expenses:
        Expenses[category].append(amount)
        print("Amount added sucessfully")
    else:
        print("Invalid category")

#function to add the total of a expense category
def category_addition(category):
     #if the category user entered is in Expense dict then add the total and show the results to the user
    if category in Expenses:
        total = sum(Expenses[category])
        print(f"Total expense for the {category} is {total}.")
    else:
        print("Invalid category")

#Function to check the total and avegage of all categories
def category_total():
    #if the user enter 3 then add all the categories and show the average to the user
    for category, amounts in Expenses.items():
        total = sum(amounts)
        if len(amounts) > 0:
            average = amounts / len(amounts)
        else:
            average = 0
        print(f'Total of all categories {total}.')
        print(f"Average of all categories {average:.2f}.")

#using a while loop the program runs until the user terminates
while True:
    print("Please enter 1 to add a expense")
    print("Please enter 2 to check the total of a category")
    print("Please enter 3 to check the total and average of all categories")
    print("Please eneter 4 if you want to exit the program")

    user_preference = input("Please enter your preference : ")

    if user_preference == 1:
        #if the user preference is 1 then use the function add_expense
        category = input("Please enter the expense category").upper()
        try:
            #use exception handling to check does the user enter the expense price grater than 0
            amount = input("Please enter the amount : ")
            if amount <= 0:
                print("Amount must be greater than 0")
            else:
                add_expenses(category,amount)
        except:
            print("Invalid amount")

    elif user_preference == 2:
    #if user prefrence is 2 then use the function category_addition
        category = input("Please enter the expense category").upper()
        category_addition(category)

    #if user prefrence is 3 then use the function category_total
    elif user_preference == 3:
        category_total()

    #if the user preference is 4 then terminate the program
    elif user_preference == 4:
        print("Thank you!")
        break
    else:
    #If the user input is either of them then print a error message
        print("Invalid category please try again")