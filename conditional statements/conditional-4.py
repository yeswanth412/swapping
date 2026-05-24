a=int(input("enter the number:"))       #input a number
if a%5==0 and a%11==0:                  #check if the number is divisible by both 5 and 11
    print("the number ",a," divisible by both 5 and 11")
elif a%5==0:                            #check if the number is divisible by 5
    print("the number",a,"is only divisible by 5")
elif a%11==0:                           #check if the number is divisible by 11
    print("the number",a,"is only divisible by 11")
else:                                   #if the number is not divisible by both 5 and 11
    print("the number",a,"is not divisible by both 5 and 11")