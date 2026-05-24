a=int(input("enter the marks obtained by the student:"))#input the marks obtained by the student
print("the marks obtained by the student is:",a)
if a>=90 and a<=100:                                                   #check if the student has scored 90 or above
    print("the grade of the student is A")
elif a>=75 and a<=89:
    print('the grade of the student is B')
elif a>=50 and a<=74:
    print('the grade of the student is C')
elif a<50:
    print('the grade of the student is F','the student has failed')