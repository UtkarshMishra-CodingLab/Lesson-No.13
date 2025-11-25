P = int(input("Enter a number "))
Q = int(input("Enter another number "))
def add (P,Q):
    return P + Q
def subtract (P,Q):
    return P - Q
def multiply (P,Q):
    return P * Q
def division (P,Q):
    return P / Q
print("Please select the operation:")
print("A. ADDITION")
print("B. SUBTRACT")
print("C. MULTIPLY")
print("D. DIVISION")
choice = input("PLEASE ENTER CHOICE(A / B / C / D)")
if choice == 'A':
    print (P, "+",Q,"=", add(P,Q))
elif choice == 'B':
    print (P, "-",Q,"=", subtract(P,Q))
elif choice == 'C':
    print (P, "x",Q,"=", multiply(P,Q))
elif choice == 'D':
    print (P, "÷",Q,"=", division(P,Q))
else:
    print ("YOU SMIRKY NOOB, THIS IS A INVALID OUTPUT!!")