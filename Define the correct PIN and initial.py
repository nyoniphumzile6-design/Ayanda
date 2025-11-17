# bank pin
correct_pin = "1234"
balance = 1000


# Function to verify PIN
def verify_pin():
    attempts = 0
    while attempts < 3:
        pin = input("Enter your PIN: ")
        if pin == correct_pin:
            return True
        else:
            attempts += 1
            print(f"Incorrect PIN. {3 - attempts} attempts remaining.")
    print("Too many incorrect attempts. Exiting.")
    return False


# ATM operations
def atm_operations():
    global balance
    while True:
        print("\nOptions:")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            print(f"Current balance: R{balance}")
        elif choice == "2":
            amount = int(input("Enter amount to deposit: R"))
            balance += amount
            print(f"Deposited R{amount}. Current balance: R{balance}")
        elif choice == "3":
            amount = int(input("Enter amount to withdraw: R"))
            if amount <= balance:
                balance -= amount
                print(f"Withdrew R{amount}. Current balance: R{balance}")
            else:
                print("Insufficient balance.")
        elif choice == "4":
            print("Exiting program.")
            break
        else:
            print("Invalid option.")


# Main function
def main():
    if verify_pin():
        atm_operations()


if __name__ == "__main__":
    main()
