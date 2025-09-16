import math
class ptB2 : 
    def __init__(self, a , b , c) : 
        self.a = a 
        self.b = b 
        self.c = c 
    def tinhDelta(self) : 
        delta = self.b * self.b - 4 * self.a * self.c
        return delta 
    def tinhNghiem(self, delta) : 
        if (delta < 0) : 
            print("Phuong trinh vo nghiem ")
        else : 
            x1 = round((-self.b + math.sqrt(delta)) /  (2 * self.a), 2)
            print("X1 = ",x1)
            x2 = round((-self.b - math.sqrt(delta)) /  (2 * self.a), 2) 
            print("X2 = ", x2)
def nhap() : 
    print("Nhap vao 3 tham so a b c")
    a = int(input("Nhap vao tham so a : "))
    b = int(input("Nhap vao tham so b : "))
    c = int(input("Nhap vao tham so c : "))
    pt1 = ptB2(a , b , c) 
    return pt1 
def luuFile(pt1) : 
    with open("ptb2.txt", "w") as file : 
        file.write(f"{pt1.a}\n")
        file.write(f"{pt1.b}\n")
        file.write(f"{pt1.c}\n")

pt1 = nhap() 
print("Delta : ", pt1.tinhDelta()) 
pt1.tinhNghiem(pt1.tinhDelta())
luuFile(pt1)
 

