class subject : 
    def __init__(self, ma , ten , sotc ) : 
        self.ma = ma
        self.ten = ten 
        self.sotc = sotc
    def hienThi(self) : 
        print("Ma mon hoc : ", self.ma) 
        print("Ten mon hoc : ", self.ten)
        print("So tc : ", self.sotc)
dsMH = []
def nhapDSMH() : 
    number = int(input("Nhap so luong mon hoc : "))
    for i in range (number) : 
        ma = input("Nhap ma mon     hoc : " )
        ten = input("Nhap ten mon hoc : ")
        sotc = input("Nhap so tc : ")
        mh = subject(ma , ten , sotc) 
        dsMH.append(mh)
def hienThiMH() : 
    print("Danh sach mon hoc ")
    for i in dsMH : 
        print("Thong tin mon hoc")
        i.hienThi()
def themMH() : 
    soMonHoc = int(input("Nhap so mon hoc can them : ") )
    for i in range(soMonHoc) :
        ma = input("Nhap ma mon hoc : ")
        ten = input("Nhap ten mon hoc : ")
        sotc = input("Nhap so tin chi : ")
        mh = subject(ma , ten , sotc) 
        dsMH.append(mh)
def xoaTheoMa(ma1)  :   
    for i in range(len(dsMH)) : 
        if dsMH[i].ma == ma1 : 
            del dsMH[i]                                                                                     
            break
def timKiem(thongTin) : 
    for i in range(len(dsMH)) : 
        if (dsMH[i].ma == thongTin or dsMH[i].ten == thongTin or dsMH[i].sotc == thongTin) :
            dsMH[i].hienThi()

nhapDSMH() 
hienThiMH()
# themMH()

# hienThiMH()
ma1 = input("Nhap ma mon hoc can xoa : ")
xoaTheoMa(ma1)
hienThiMH()
thongTin = input("Nhap thong tin can tim : ")
timKiem(thongTin)
