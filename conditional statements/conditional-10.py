a=int(input("enter the age of the person:"))#input the age of the person
b=input("is it weekend? (yes/no):")=="yes"#input if it is weekend or not
if a<5:
    print("the ticket is free")
elif a>=5 and a<=18 and b==False:
    print("the price of the ticket is 100 ")
elif a>=5 and a<=18 and b==True:
    print("the price of the ticket is 150")
elif a>18 and a<=60 and b==False:
    print("the price of the ticket is 200")
elif a>18 and a<=60 and b==True:
    print("the price of the ticket is 250")
elif a>60 and b==False:
    print("the price of the ticket is 120")
elif a>60 and b==True:
    print("the price of the ticket is 170")