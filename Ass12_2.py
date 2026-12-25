# Accept one number and print its factors

def Factors(No):
    for i in range(1, No + 1):
        if No % i == 0:
            print(i, end=" ")
    print()

def main():
    Value = int(input("Enter number : "))
    Factors(Value)

if __name__ == "__main__":
    main()
