# Accept marks and display grade

def Grade(Marks):
    if Marks >= 75:
        print("Distinction")
    elif Marks >= 60:
        print("First Class")
    elif Marks >= 50:
        print("Second Class")
    else:
        print("Fail")

def main():
    Marks = float(input("Enter marks : "))

    if Marks < 0 or Marks > 100:
        print("Invalid marks")
    else:
        Grade(Marks)

if __name__ == "__main__":
    main()
