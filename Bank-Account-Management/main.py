from bank_account import BankAccount


def main():
    account = BankAccount("Ali", 5000)
    print(account)

    account.deposit(2000)
    account.withdraw(1000)

    print("\nTransaction history:")
    print(account.history)
    print("Number of transactions:", len(account))

    print("First transaction:", account[0])
    print("Second transaction:", account[1])

    try:
        account.balance = -500
    except ValueError as error:
        print("\nBalance error:", error)

    acc2 = BankAccount("Reza", 3000)

    print("\nAre the accounts equal?", account == acc2)
    print("Is the first account greater?", account > acc2)

    acc3 = account + acc2
    print("\nNew account after addition:")
    print(acc3)
    print("Representation:", repr(acc3))

    acc2 += 1000
    print("\nSecond account after += 1000:")
    print(acc2)
    print("Second account history:", acc2.history)

    account.close_account()

    try:
        account.deposit(500)
    except ValueError as error:
        print("\nDeposit error:", error)

    print("\nAccount balance as float:", float(account))

    if account:
        print("The account is active and has a balance.")
    else:
        print("The account is inactive or has no balance.")


if __name__ == "__main__":
    main()
