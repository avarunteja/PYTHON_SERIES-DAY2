balance = int(input("Enter the amount in ATM ACCOUNT: "))

def check_balance():
    print("Your current balance is:", balance)

def deposit(amount):
    global balance
    balance += amount
    print("Amount deposited successfully. New balance:", balance)

def withdraw(amount):
    global balance
    if amount > balance:
        print("Insufficient balance. Current balance:", balance)
    else:
        balance -= amount
        print("Amount withdrawn successfully. New balance:", balance)

def main():
    while True:
        print("\n1. Check balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            check_balance()
        elif choice == 2:
            amount = int(input("Enter amount to deposit: "))
            deposit(amount)
        elif choice == 3:
            amount = int(input("Enter amount to withdraw: "))
            withdraw(amount)
        elif choice == 4:
            print("Thank you for using ATM. Goodbye!")
            break
        else:
            print("Invalid choice")

main()