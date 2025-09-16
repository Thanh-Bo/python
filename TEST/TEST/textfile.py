class information : 
    def __init__(self, code, name , address , kw) : 
        self.code = code 
        self.name = name 
        self.address = address 
        self.kw = kw 
    def show (self) :
        print("Ma ho : ", self.code) 
        print("Ten chu ho : ", self.name)
        print("Dia chi : ", self.address)
        print("So dien tieu thu : ", self.kw)
Manage = []
def Nhap() : 
    n = int(input("So luong ho gia dinh : "))
    for i in range(n) : 
        code = input("Ma ho : ")
        name = input("Ten chu ho : ")
        address = input("Dia chi : ")
        kw = int(input("So dien tieu thu : "))
        family = information(code, name, address, kw)
        Manage.append(family)
def electricityBill(kw) : 
    tienDien = 0 
    if kw <= 100 : 
        tienDien = kw * 1500 
    elif  101 <= kw <= 200 :
        tienDien = 100 * 1500 + (kw - 100) * 2000
    elif 201 <= kw >= 300 : 
        tienDien =  100 * 150 + 100 * 2000 + (kw - 200) * 2500
    else : 
        tienDien = 100 * 1500 + 100 * 2000 + 100 * 2500 + (kw - 300) * 3000
    tienDien *= 1.10
    return tienDien
def hienThi() : 
    for i in range(len(Manage)) :
        print("Thong tin cua chu ho gia dinh ", i + 1) 
        Manage[i].show()
        print("Tien dien phai tra : ", electricityBill(Manage[i].kw))
def ghiFile() : 
    with open("Data.txt", "a") as file : 
        file.write("Ma ho\tTen chu ho\tDia chi\tSo dien\tTien dien phai tra\n")
        for i in range(len(Manage)) : 
            family = Manage[i]
            tienDien = electricityBill(family.kw)
            file.write(f"{family.code}\t{family.name}\t{family.address}\t{family.kw}\t{tienDien}\n")

Nhap()
hienThi()
ghiFile()