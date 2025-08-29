import json

# Global lists to store transactions
transaction_dates = []
transaction_descriptions = []
transaction_amounts = []
transaction_type = []

# File handling functions
def load_transactions():
    global transaction_dates, transaction_descriptions, transaction_amounts, transaction_type
    try:
        with open('transactions.json', 'r') as file:
            data = json.load(file)
            transaction_dates = data.get('dates', [])
            transaction_descriptions = data.get('descriptions', [])
            transaction_amounts = data.get('amounts', [])
            transaction_type = data.get('type', [])
    except FileNotFoundError:
        print("File 'transactions.json' not found. Starting with empty transaction records.")
        transaction_dates = []
        transaction_descriptions = []
        transaction_amounts = []
        transaction_type = []
    except Exception as e:
        print("An error occurred while loading transactions:", e)

def save_transactions():
    global transaction_dates, transaction_descriptions, transaction_amounts, transaction_type
    try:
        data = {'dates': transaction_dates, 'descriptions': transaction_descriptions, 'amounts': transaction_amounts, 'type': transaction_type}
        with open('transactions.json', 'w') as file:
            json.dump(data, file)
    except Exception as e:
        print("An error occurred while saving transactions:", e)

# Feature implementations
def add_transaction():
    global transaction_dates, transaction_descriptions, transaction_amounts, transaction_type
    try:
        date = input("Enter transaction date: ")
        description = input("Enter transaction description: ")
        amount = float(input("Enter transaction amount: "))
        Type = input("Enter transaction type(income/expense): ")
        transaction_dates.append(date)
        transaction_descriptions.append(description)
        transaction_amounts.append(amount)
        transaction_type.append(Type)
        save_transactions()
        print("Transaction added successfully.")
    except ValueError:
        print("Invalid input. Please enter a valid amount.")
    except Exception as e:
        print("An error occurred:", e)

def view_transactions():
    global transaction_dates, transaction_descriptions, transaction_amounts, transaction_type
    try:
        if not transaction_dates:
            print("No transactions found.")
            return
        print("\nTransactions:")
        for i in range(len(transaction_dates)):
            print(f"{i+1}. Date: {transaction_dates[i]}, Description: {transaction_descriptions[i]}, Amount: {transaction_amounts[i]}, Type: {transaction_type[i]}")
    except Exception as e:
        print("An error occurred:", e)

def update_transaction():
    global transaction_dates, transaction_descriptions, transaction_amounts, transaction_type
    try:
        view_transactions()
        index = int(input("Enter the index of transaction to update: ")) - 1
        if 0 <= index < len(transaction_dates):
            date = input("Enter new date: ")
            description = input("Enter new description: ")
            amount = float(input("Enter new amount: "))
            Type = input("Enter new type(income/expense): ")
            transaction_dates[index] = date
            transaction_descriptions[index] = description
            transaction_amounts[index] = amount
            transaction_type[index] = Type
            save_transactions()
            print("Transaction updated successfully.")
        else:
            print("Invalid index.")
    except ValueError:
        print("Invalid input. Please enter a valid amount.")
    except Exception as e:
        print("An error occurred:", e)

def delete_transaction():
    global transaction_dates, transaction_descriptions, transaction_amounts, transaction_type
    try:
        view_transactions()
        index = int(input("Enter the index of transaction to delete: ")) - 1
        if 0 <= index < len(transaction_dates):
            del transaction_dates[index]
            del transaction_descriptions[index]
            del transaction_amounts[index]
            del transaction_type[index]
            save_transactions()
            print("Transaction deleted successfully.")
        else:
            print("Invalid index.")
    except ValueError:
        print("Invalid input. Please enter a valid index.")
    except Exception as e:
        print("An error occurred:", e)

def display_summary():
    global transaction_amounts,transaction_type
    try:
        if not transaction_amounts:
            print("No transactions found.")
            return
        total_income = sum(amount for amount, Type in zip(transaction_amounts, transaction_type) if Type == "income")
        total_expense =  sum(amount for amount, Type in zip(transaction_amounts, transaction_type) if Type == "expense")
        print("\nSummary:")
        print(f"Total Income: {total_income}")
        print(f"Total Expenses: {total_expense}")
    except Exception as e:
        print("An error occurred:", e)

def main_menu():
    load_transactions()  # Load transactions at the start
    while True:
        print("\nPersonal Finance Tracker")
        print("1. Add Transaction")
        print("2. View Transactions")
        print("3. Update Transaction")
        print("4. Delete Transaction")
        print("5. Display Summary")
        print("6. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            add_transaction()
        elif choice == '2':
            view_transactions()
        elif choice == '3':
            update_transaction()
        elif choice == '4':
            delete_transaction()
        elif choice == '5':
            display_summary()
        elif choice == '6':
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main_menu()
