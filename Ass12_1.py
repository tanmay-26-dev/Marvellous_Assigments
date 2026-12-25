# Accept one character and check whether it is vowel or consonant

def CheckVowel(Ch):
    if Ch.lower() in ['a', 'e', 'i', 'o', 'u']:
        print("Vowel")
    else:
        print("Consonant")

def main():
    Value = input("Enter character : ")

    if len(Value) == 1 and Value.isalpha():
        CheckVowel(Value)
    else:
        print("Please enter only one alphabet")

if __name__ == "__main__":
    main()
