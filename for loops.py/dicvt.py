print("1. Withdraw")
print("2. Deposit")
print("3. Balance")

choice = input("Enter choice: ")

match choice:
    case "1":
        print("Deposit selected")

    case "2":
        print("Withdraw selected")

    case "3":
        print("Balance selected")

    case _:
        print("Invalid option")