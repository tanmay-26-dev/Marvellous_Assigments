# Accept one number and print sum of digits

def SumDigits(No):
    No = abs(No)
    Sum = 0

    while No > 0:
        Digit = No % 10
        Sum = Sum + Digit
        No = No // 10

    return Sum

def main():
    Value = int(input("Enter number : "))
    print(SumDigits(Value))

if __name__ == "__main__":
    main()
