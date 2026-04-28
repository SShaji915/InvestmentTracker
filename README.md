# Investment Tracker

## Description
This Python program allows users to manage their investments by adding, viewing, and deleting entries. Investments are stored in a dictionary with details including the name/type, total cost, and date of expenditure. The program runs in a loop until the user chooses to exit.

## Features
- Add Investment: Input the name (type), amount, and date to add an investment. 
- View Investments: Display all current investments in a tabular format using the `tabulate` library.
- Delete Investment: Remove an investment by name; handles cases where the investment is not found.
- Exit Program: Safely exit the application.

## Requirements
- Python 3.x
- `tabulate` library (install via `pip install tabulate`)

## Usage
1. Run the program: `python InvestmentTracker.py`
2. Follow the menu prompts.
3. Inputs are case-insensitive for choices.

## Example Experience
- Adding an investment: Enter name (e.g., "stocks"), amount (e.g., 100), and date (e.g., "6/1/2025").
