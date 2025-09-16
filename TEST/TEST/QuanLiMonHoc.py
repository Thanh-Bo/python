class MonHoc: 
    def __init__(self , ma, ten , soTC) : 
        self.ma = ma 
        self.ten = ten 
        self.soTC = soTC

    def hienThi(self) : 
        print("Ma mon hoc : ", self.ma) 
        print("Ten mon hoc : ", self.ten) 
        print("So tin chi : ", self.soTC)
dsMH = [] 
def nhapDSMH () : 
    n = int(input("Nhap so luong mon hoc : "))
    for i in range (n) : 
        maMH = input("Nhap ma mon hoc : ") 
        tenMH = input("Nhap ten mon hoc : ")
        soTC = input("Nhap so tin chi : ")
        mh = MonHoc(maMH , tenMH , soTC) 
        dsMH.append(mh) 
def hienthiDSMH() : 
    print("Danh sach mon hoc ")
    for i in range(len(dsMH)) : 
        print("Thong tin mon hoc ", i + 1)
        dsMH[i].hienThi()
def themMH()  : 
    print("Nhap thon tin mon hoc can them : ")
    maMH = input("Nhap ma mon hoc : ")
    ten = input("Nhap ten mon hoc : ")
    soTC = input("Nhap so tin chi : ")
    mh = MonHoc(maMH, ten , soTC) 
    dsMH.append(mh) 

def XoaMH(maXoa) : 
    for i in dsMH : 
        if (i.ma == maXoa) : 
            dsMH.remove(i)
def timMH(thongTin) : 
    for i in range(len(dsMH)) : 
        if dsMH[i].ma == thongTin or dsMH[i].ten == thongTin or dsMH[i].soTC == thongTin : 
            dsMH[i].hienThi()

def ghiDSMHvaoTep() : 
    with open("subject.txt ", "w") as file : 
        file.write(str(len(dsMH)) + "\n")
        for i in range(len(dsMH)) : 
            file.write(dsMH[i].ma + "\n") 
            file.write(dsMH[i].ten + "\n")
            file.write(dsMH[i].soTC+ "\n")
nhapDSMH() 
ghiDSMHvaoTep()
hienthiDSMH()
# themMH()
# print("Mon hoc sau khi them : ")
# hienthiDSMH()
# maXoa = input("Nhap ma so mon hoc can xoa : ")
# XoaMH(maXoa)
# print("Danh sach mon hoc sau khi xoa")
# hienthiDSMH()
# thongTin = input("Nhap thon tin can tim ") 
# timMH(thongTin)
# thongTin = input("Nhap thon tin can tim ") 
# timMH(thongTin)
# thongTin = input("Nhap thon tin can tim ") 
# timMH(thongTin)
