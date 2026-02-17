Balance = 5000

print("Enter the choice 1.Deposit,2.withdram,3.Check Balance")

choice = int(input("Enter the choice: \n"))

if choice == 1:
    Depo = int(input("Enter the amount to deposit: "))
    Balance += Depo
    print("The balance is ", Balance)

elif choice == 2:
    WithDraw = int(input("Enter the amount to withdraw:"))
    if WithDraw <= Balance:
        Balance -= WithDraw
        print("The Balance is ", Balance)
    else :
        print("insufficient balance.....")

elif choice == 3:
    print(Balance)