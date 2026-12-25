# Accept one number and print reverse of that number

def ReverseNumber(No):
    Temp = abs(No)
    Rev = 0

    while Temp > 0:
        Digit = Temp % 10
        Rev = Rev * 10 + Digit
        Temp = Temp // 10

    if No < 0:
        Rev = -Rev

    return Rev

def main():
    Value = int(input("Enter number : "))
    print(ReverseNumber(Value))

if __name__ == "__main__":
    main()
