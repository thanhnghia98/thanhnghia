class Triple:
    def __init__(self,a,b,c):
        self.a=a
        self.b=b
        self.c=c
    def capnhat(self):
        self.a=int(input("nhap a:"))
        self.b=int(input("nhap b:"))
        self.c=int(input("nhap c:"))
    def tinhtong(self):
        return self.a+self.b+self.c
    def change(self,a,b,c):
        self.a=a
        self.b=b
        self.c=c
    def istriange(self):
        if self.a>0 and self.b>0 and self.c>0:
            if self.a + self.b > self.c and self.b + self.c > self.a and self.a + self.c > self.b:
                return True
            return False