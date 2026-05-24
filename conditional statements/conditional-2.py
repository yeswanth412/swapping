a=int(input("enter the first number:"))#input a number
b=int(input("enter the second number:"))
if a>b:                                 #check if the first number is greater than the second number
    print("the first number ",a,'is greater than the second number',b)
elif a==b:                              #check if both the numbers are equal
    print("both the numbers are equal")
else:
    print("the second number ",b,'is greater than the first number',a)