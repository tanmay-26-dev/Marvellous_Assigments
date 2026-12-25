# Accept length and width of rectangle and print area

def Area(Length, Width):
    return Length * Width

def main():
    Length = float(input("Enter length : "))
    Width = float(input("Enter width : "))
    print("Area of rectangle is :", Area(Length, Width))

if __name__ == "__main__":
    main()
