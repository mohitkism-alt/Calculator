import math

while True:
    user = input("\nType START to use calculator or EXIT to stop:").lower()
    if user == "exit":
        print("Calculator Closed")
        break
    elif user == "start":
        num1 = float(input("Enter first number:"))

        op = input("""
Choose operations:
+  Addition
-  Subtraction
*  Multiplication
/  Division
%  Modulus
** Power
// Floor Division
sq Square
sqrt Square Root                  
                   
Enter operation:  
""") 
        if op in["+","-","*","/","%","**","//"]:
            num2 = float(input("Enter second number:"))

        if op == "+":
            print("Result =",num1+num2)

        elif op == "-":
            print("Result =",num1-num2)

        elif op == "*":
            print("Result =",num1*num2)

        elif op == "/":
            if num2!=0:
                print("Result =",num1 / num2)
            else:
                print("Cannot divide by zero")  

        elif op == "%":
            print("Result =",num1 % num2)

        elif op == "**":
            print("Result =",num1 ** num2)

        elif op == "//":
            print("Result =",num1 // num2)

        elif op == "sq":
            print("Square =",num1**2)

        elif op == "sqrt":
            if num1>=0:
                print("Square Root =",math.sqrt(num1))
            else:
                print("Invalid input")   

        else:
            print("Invalid operation")

    else:
        print("Enter START or EXIT only")                                      
                                   