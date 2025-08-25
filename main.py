from bank import Bank

def main():
    bank = Bank()

    while True:
        print("\n=== Bank Menu ===")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. View Account Details")
        print("5. Exit")
        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                account_id = input("Enter account ID: ")
                name = input("Enter name: ")
                balance = float(input("Enter initial balance: "))
                bank.create_account(account_id, name, balance)
                print("Account created successfully.")

            elif choice == "2":
                account_id = input("Enter account ID: ")
                acc = bank.find_account_by_id(account_id)
                if not acc:
                    print(f"Error: Account with ID {account_id} not found.")
                else:
                    amount = float(input("Enter deposit amount: "))
                    new_balance = bank.deposit_to_account(account_id, amount)
                    print(f"Deposited successfully. New balance: {new_balance}")

            elif choice == "3":
                account_id = input("Enter account ID: ")
                acc = bank.find_account_by_id(account_id)
                if not acc:
                    print(f"Error: Account with ID {account_id} not found.")
                else:
                    amount = float(input("Enter withdrawal amount: "))
                    new_balance = bank.withdraw_from_account(account_id, amount)
                    print(f"Withdrawal successful. New balance: {new_balance}")

            elif choice == "4":
                account_id = input("Enter account ID: ")
                details = bank.show_account_details(account_id)
                print(f"\nAccount ID: {details['id']}")
                print(f"Name: {details['name']}")
                print(f"Balance: {details['balance']}")
                print("Transactions:")
                for t in details["transactions"]:
                    print(f" - {t}")

            elif choice == "5":
                print("Exiting the system. Goodbye!")
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
