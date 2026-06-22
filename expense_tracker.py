total = 0

while True:
    expense = input("Enter expense amount or done : ")

    if expense.lower() == "done":
        break

    try:
        expense = float(expense)
        total = total + expense
        print("Current Total:", total)

    except ValueError:
        print("Invalid Input! Please enter a valid number.")

print("\nTotal Spent:", total)
print("Thank you for using Expense Tracker!")