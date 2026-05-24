def swap(a,b,method):
    match method:
        case 1:
            temp = a
            a = b
            b = temp
            print("swaping using temp variable")
        case 2:
            a = a + b
            b = a - b
            a = a - b
            print("swaping using arthimetic operator")
        case 3:
            a = a ^ b
            b = a ^ b
            a = a ^ b
            print("swaping using bitwise operator")
        case 4:
             if a==0 or b==0:
                 print("swaping cannot be used using this method")
             elif a!=0 and b!=0:
                        a = a * b
                        b = a / b
                        a = a / b
                        print("swaping using division and multiplication")
        case 5:
            a = a ^ b
            b = a ^ b
            a = a ^ b
            print("Swapping using XOR Operator")
        case _:
            print("Invalid method selected")
    print("After swapping: a =", a, "b =", b)
    
a = int(input("Enter the value of a: "))
b = int(input("Enter the value of b: "))
print("Select the method for swapping:")
print("1. Using Temporary Variable")
print("2. Using Arithmetic Operators")
print("3. Using Bitwise Operators")
print("4. Using Division and Multiplication")
print("5. Using XOR Operator")  
method = int(input("Enter the method number (1-5): "))  
swap(a, b, method)

