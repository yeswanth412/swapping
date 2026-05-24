a=int(input("enter the number of units:")) #input the number of units
print("the number of units is:",a)
if a<=100:                             #check if the number of units is less than or equal to 100
    print("the total electricity bill is:",a*5) #calculate the total electricity bill
elif a>=100 and a<=200:
    print("the total electricity bill is:",100*5+(a-100)*7) 
elif a>200:
    print("the total electricity bill is:",100*5+100*7+(a-200)*10)
