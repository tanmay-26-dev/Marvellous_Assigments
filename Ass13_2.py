# Accept radius of circle and print area

def Area(Radius):
    PI = 3.14
    return PI * Radius * Radius

def main():
    Radius = float(input("Enter radius : "))
    print("Area of circle is :", Area(Radius))

if __name__ == "__main__":
    main()
