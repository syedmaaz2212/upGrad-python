num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
op = input("Enter the operator (+, -, /, *): ")

if(op == "+"):
    print(f"Total: {num1+num2}")
elif(op == "-"):
    print(f"Total: {num1-num2}")
elif(op == "*"):
    print(f"Total: {num1*num2}")
elif(op == "/"):
    if(num2 == 0):
        print("Cannot divide by 0")
    else:
        print(f"Total: {num1/num2}")
else:
    print("Invalid operator")