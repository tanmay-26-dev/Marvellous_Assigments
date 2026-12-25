# Accept one number and check whether it is perfect number or not

def CheckPerfect(No):
    Sum = 0

    for i in range(1, No):
        if No % i == 0:
            Sum = Sum + i

    return No > 0 and Sum == No

def main():
    Value = int(input("Enter number : "))

    if CheckPerfect(Value):
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

if __name__ == "__main__":
    main()
