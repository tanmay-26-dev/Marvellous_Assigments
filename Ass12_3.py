# Accept two numbers and print addition, subtraction, multiplication and division

def Calculate(No1, No2):
    print("Addition is :", No1 + No2)
    print("Subtraction is :", No1 - No2)
    print("Multiplication is :", No1 * No2)

    if No2 == 0:
        print("Division by zero is not possible")
    else:
        print("Division is :", No1 / No2)

def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))
    Calculate(Value1, Value2)

if __name__ == "__main__":
    main()
