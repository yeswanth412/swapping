a=int(input("enter the balance in the account:"))
b=int(input("enter the withdrawl amount:"))#input the balance in the account
if b>a:                                 #check if the withdrawl amount is greater than the balance in the account
    print("insufficient balance")
elif b<=a:
    print("withdrawl successful"),print("the remaining balance in the account is:",a-b)
