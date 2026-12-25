# Accept one number and check whether it is palindrome or not

def CheckPalindrome(No):
    Temp = No
    Rev = 0

    while Temp > 0:
        Digit = Temp % 10
        Rev = Rev * 10 + Digit
        Temp = Temp // 10

    return Rev == No

def main():
    Value = int(input("Enter number : "))

    if CheckPalindrome(Value):
        print("Palindrome")
    else:
        print("Not a Palindrome")

if __name__ == "__main__":
    main()
