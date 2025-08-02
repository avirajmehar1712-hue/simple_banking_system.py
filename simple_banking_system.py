accounts = {}

def create_account():
    username = input("Enter a username: ")
    if username in accounts:
        print("Username already exists.")
        return
    pin = input("Set a 4-digit PIN: ")
    accounts[username] = {"pin": pin, "balance": 0}
    print("Account created successfully!\n")

def deposit():
    username = input("Enter your username: ")
    pin = input("Enter your PIN: ")
    if username in accounts and accounts[username]["pin"] == pin:
        amount = float(input("Enter amount to deposit: ₹"))
        accounts[username]["balance"] += amount
        print(f"₹{amount} deposited. New Balance: ₹{accounts[username]['balance']}\n")
    else:
        print("Invalid credentials.\n")

def withdraw():
    username = input("Enter your username: ")
    pin = input("Enter your PIN: ")
    if username in accounts and accounts[username]["pin"] == pin:
        amount = float(input("Enter amount to withdraw: ₹"))
        if amount <= accounts[username]["balance"]:
            accounts[username]["balance"] -= amount
            print(f"₹{amount} withdrawn. New Balance: ₹{accounts[username]['balance']}\n")
        else:
            print("Insufficient balance.\n")
    else:
        print("Invalid credentials.\n")

def check_balance():
    username = input("Enter your username: ")
    pin = input("Enter your PIN: ")
    if username in accounts and accounts[username]["pin"] == pin:
        print(f"Current Balance: ₹{accounts[username]['balance']}\n")
    else:
        print("Invalid credentials.\n")

def main():
    while True:
        print("====== Simple Bank System ======")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Check Balance")
        print("5. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            create_account()
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            check_balance()
        elif choice == "5":
            print("Thank you for using the bank system!")
            break
        else:
            print("Invalid option.\n")

main()
