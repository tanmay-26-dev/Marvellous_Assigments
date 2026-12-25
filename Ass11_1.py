# Accept one number and check whether it is prime or not

def CheckPrime(No):
    if No < 2:
        return False

    for i in range(2, int(No ** 0.5) + 1):
        if No % i == 0:
            return False

    return True

def main():
    Value = int(input("Enter number : "))

    if CheckPrime(Value):
        print("Prime Number")
    else:
        print("Not a Prime Number")

if __name__ == "__main__":
    main()
