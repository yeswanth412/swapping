a=int(input("enter the age of the person:"))#input the age of the person
if a<18:                                    #check if the person is a minor
    print("the person is a minor",'the person is not eligible to vote')  
elif a==18:
    print("the person is an adult",'the person is eligible to vote')
else:
    print("the person is an adult",'the person is eligible to vote')