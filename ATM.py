pin="1234"
balance=5000.00
in_pin=input("Enter the Pin: ")
if(in_pin==pin):
    op=int(input("Enter the operation 1 for withdraw 2 for check balance: "))
    if(op==2):
        print(f"Your current balance {balance}")
    elif(op==1): 
        w=float(input("Enter the Value you need to withdraw: "))
        if(w<=balance):
            print(f"Successful operation, Now Your balance= {balance-w}")
        else:
            print("Sorry, You don't have this amount.")
else:
    print("Invalid Password ")

