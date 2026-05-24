a=int(input("enter the year:"))#input the year
print("the year is:",a)
if a%4==0 and a%100!=0 or a%400==0:   #check if the year is a leap year
    print("the year ",a,"is a leap year")
else:
    print("the year ",a,"is not a leap year")