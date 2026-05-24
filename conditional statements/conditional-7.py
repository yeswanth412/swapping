a=int(input("enter the first angle of the triangle:"))#input the first angle of the triangle    
b=int(input("enter the second angle of the triangle:"))#input the second angle of the triangle
c=int(input("enter the third angle of the triangle:"))#input the third angle of the triangle
if a+b+c==180: #check if the sum of the angles is equal to 180
    print("the triangle is valid")
else:
    print("the triangle is not valid")