# Accept one number and print binary equivalent

def Binary(No):
    if No == 0:
        return "0"

    Result = ""
    while No > 0:
        Result = str(No % 2) + Result
        No = No // 2

    return Result

def main():
    Value = int(input("Enter number : "))

    if Value < 0:
        print("Please enter a positive number")
    else:
        print("Binary equivalent is :", Binary(Value))

if __name__ == "__main__":
    main()
