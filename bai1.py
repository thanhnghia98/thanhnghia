class Hocsinh:
    def __init__(self,hoten,diachi,chieucao,cannang,hocluc):
        self.hoten=hoten
        self.diachi=diachi
        self.chieucao=chieucao
        self.cannang=cannang
        self.hocluc=hocluc
# phuong thuc cap nhat
    def capnhat(self):
        self.hoten = input("nhap hoten:")
        self.diachi = input("nhap diachi:")
        self.chieucao = input("nhap chieucao:")
        self.cannang = input("nhap cannang:")
        self.hocluc = input("nhap hocluc:")
# phuong thuc xem thong tin
    def xemthongtinh(self):
        print("ho ten:",self.hoten)
        print("diachi:",self.diachi)
        print("chieucao:",self.chieucao)
        print("cannang:",self.cannang)
        print("hocluc:",self.hocluc)
