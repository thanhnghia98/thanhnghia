class Nguoi:
    def __init__(self,hoten):
        self.hoten = hoten
class Sinhvien(Nguoi):
    def __init__(self,hoten,nganh,diem):
        Nguoi.__init__(self,hoten)
        self.nganh = nganh
        self.diem = diem
# nhap ds sv
ds=[]
n=int(input("nhap so sv:"))
for i in range(n):
    print("sinh vien thu",i+1)
    hoten=input("nhap ho ten:")
    nganh=input("nhap nganh:")
    diem=float(input("nhap diem:"))
    sv=Sinhvien(hoten,nganh,diem)
    ds.append(sv)
# hien thi
print("ds sv:")
for sv in ds:
    print("ho ten:",sv.hoten)
    print("nganh ten:",sv.nganh)
    print("diem:",sv.diem)
 