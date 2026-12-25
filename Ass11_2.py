# Accept one number and print count of digits

def CountDigits(No):
    No = abs(No)

    if No == 0:
        return 1

    Count = 0
    while No > 0:
        Count = Count + 1
        No = No // 10

    return Count

def main():
    Value = int(input("Enter number : "))
    print(CountDigits(Value))

if __name__ == "__main__":
    main()
