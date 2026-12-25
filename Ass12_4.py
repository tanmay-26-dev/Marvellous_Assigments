# Accept one number and print that many numbers starting from 1

def Display(No):
    for i in range(1, No + 1):
        print(i, end=" ")
    print()

def main():
    Value = int(input("Enter number : "))
    Display(Value)

if __name__ == "__main__":
    main()
