# This program allows the user to input their investments and store them in a dictionary. 
# The user can also view all of their current investments and delete any investments they no longer want to keep track of. 
# The program will continue to run until the user chooses to exit.

# Import the tabulate function to display the investments in a table format.
from tabulate import tabulate

# Create an empty dictionary to store the user's investments.
user_investments = {}

# Start an infinite loop with 4 options for the user to choose from. 
while True:
    choice = input("Would you like to\na. Add an investment\nb. See all current investments.\nc. Delete an investment.\nd. Exit Program. \nChoose a, b, c or d: ")

# If the user chooses option a, they will be entering a new investment in the dictionary.
    if choice.lower() == "a":
        name = input("Enter the name/type of investment: ").lower()
        amount = float(input("Enter the total cost of the investment, example 70 for $70: "))
        date = input("Enter the date of your expenditure, for example 6/1/2026:")
    
        user_investments[name] = amount, date
        print("Your investment has been added to the dictionary.")
# If the user chooses option b, they will be able to see all of their current investments in a table format. 
    elif choice.lower() == "b":
        print("\n--- Current Investments ---")
        for name, (amount, date) in user_investments.items():
            print(tabulate([[name, amount, date]], headers=["Investment", "Amount", "Date"], tablefmt="grid"))
# If the user chooses optionc, they will be able to delete an investment, but if the investment is not found in the dictionary, a message will be printed. 
    elif choice.lower() == "c":
        name = input("Enter the name/type of investment you would like to delete: ").lower()
        if name not in user_investments:
            print("Investment was not found in the dictionary.")
        if name in user_investments:
            del user_investments[name]
            print("Your investment has been deleted from the dictionary.")
        
# If the user chooses option d, the program will exit.
    elif choice.lower() == "d":
        print("Exiting program.")
        break
# Handling an invalid input. 
    else:
        print("Invalid input, please enter a, b, c or d.")

