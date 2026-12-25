# Accept one number and print that many numbers in reverse order

def DisplayReverse(No):
    for i in range(No, 0, -1):
        print(i, end=" ")
    print()

def main():
    Value = int(input("Enter number : "))
    DisplayReverse(Value)

if __name__ == "__main__":
    main()
