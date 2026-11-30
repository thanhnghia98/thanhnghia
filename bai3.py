from CHUONG4.bai2 import Triple
class Tamgiac (Triple):
    def __init__(self,a,b,c,dientichtamgiac):
        Triple.__init__(self,a,b,c)
        self.dientichtamgiac = dientichtamgiac
    def dientichtamgiac(self):
        if self.istriange():
            p = self.tinhtong() / 2
            s = (p * (p - self.a) * (p - self.b) * (p - self.c)) ** 0.5
            return s
        return 0 