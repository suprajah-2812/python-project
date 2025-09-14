import csv
from datetime import datetime

FILE_NAME = "finance_data.csv"

# Initialize the CSV file with headers (only if not already created)
def init_file():
    try:
        with open(FILE_NAME, "x", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Type", "Category", "Amount", "Description"])
    except FileExistsError:
        pass  # File already exists

# Function to add a transaction
def add_transaction(t_type, category, amount, description=""):
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, t_type, category, amount, description])
    print("✅ Transaction added successfully!")

# Function to view all transactions
def view_transactions():
    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                print(row)
    except FileNotFoundError:
        print("⚠️ No data found. Please add some transactions first.")

# Function to show summary (total income, expenses, balance)
def show_summary():
    total_income = 0
    total_expense = 0

    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    amount = float(row["Amount"])
                    if row["Type"] == "Income":
                        total_income += amount
                    elif row["Type"] == "Expense":
                        total_expense += amount
                except ValueError:
                    print("⚠️ Skipping invalid amount value in file.")

        balance = total_income - total_expense

        print("\n📊 Summary Report")
        print(f"Total Income  : {total_income}")
        print(f"Total Expenses: {total_expense}")
        print(f"Balance       : {balance}")
    except FileNotFoundError:
        print("⚠️ No data file found.")

# Main program loop
def main():
    init_file()
    while True:
        print("\n📊 Personal Finance Tracker")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Transactions")
        print("4. Show Summary")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            try:
                amount = float(input("Enter income amount: "))
                category = input("Enter income category (e.g., Salary, Bonus): ")
                desc = input("Enter description (optional): ")
                add_transaction("Income", category, amount, desc)
            except ValueError:
                print("❌ Invalid amount. Please enter a number.")

        elif choice == "2":
            try:
                amount = float(input("Enter expense amount: "))
                category = input("Enter expense category (e.g., Food, Rent): ")
                desc = input("Enter description (optional): ")
                add_transaction("Expense", category, amount, desc)
            except ValueError:
                print("❌ Invalid amount. Please enter a number.")

        elif choice == "3":
            view_transactions()

        elif choice == "4":
            show_summary()

        elif choice == "5":
            print("👋 Exiting... Goodbye!")
            break

        else:
            print("❌ Invalid choice. Please select between 1-5.")


if __name__ == "__main__":
    main()


