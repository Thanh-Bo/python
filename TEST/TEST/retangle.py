class Rectangle : 
    def __init__(self, length , width) : 
        self.length = length 
        self.width = width
    def area(self) : 
        return self.width * self.length 
    def perimeter(self) : 
        return (self.width + self.length) * 2
def nhap() : 
    print("Enter ractangle information")
    length = float(input("Enter length : "))
    width = float(input("Enter width : "))
    pt1 = Rectangle(length , width)
    return pt1 
def nhapFile(pt1) : 
    with open("ptb2.txt", "w") as file : 
        file.write(str(pt1.length) + "\n")
        file.write(str(pt1.width) + "\n")
pt1 = nhap()
print("The area of the rectangle is : ", pt1.area())
print("The perimeter of the rectangle is : ", pt1.perimeter())
nhapFile(pt1)

    