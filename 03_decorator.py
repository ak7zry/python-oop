#============================================
#                    DECORATOR
#============================================

#-----------------------------------------
#  STATIC METHOD / INDEPENDENT FUNCTIONS
#-----------------------------------------
class Matematika:

    @staticmethod
    def tambah(a,b):
        return a + b

result = Matematika.tambah(10,20)
print("=========================")
print("      STATIC METHOD      ")
print("=========================")
print(result)
print("=========================")
#-----------------------------------------

#-----------------------------------------
#               CLASS METHOD
#-----------------------------------------
class akunbank:
    no = ""
    saldo = 0
    aktif = True
    
    def __init__(self, no, saldo=0):
        self.no = no
        self.saldo = saldo
    
    @classmethod
    def disabled(cls, no, saldo=0):
        result = cls(no, saldo)
        result.aktif = False
        return result
    
akun_bank1 = akunbank("1", 10000)
akun_bank2 = akunbank.disabled("2", 2000)
print("=========================")
print("      CLASS METHOD      ")
print("=========================")
print(f"Akun Bank {akun_bank1.no} Punya Saldo {akun_bank1.saldo} Dan Status {akun_bank1.aktif}")
print(f"Akun Bank {akun_bank2.no} Punya Saldo {akun_bank2.saldo} Dan Starus {akun_bank2.aktif}")
print("=========================")
#-----------------------------------------

#-----------------------------------------
#     PROPERTY METHOD KONTROL AKSES
#-----------------------------------------
class Kategori:
    __nama = ""  # menandakan attribute tidak bisa di akses langsung
    
    def set_nama(self, nama):
        if nama == "":
            raise ValueError("Nama Tidak Boleh Kosong")
        self.__nama = nama
        
    def get_nama(self):
        return self.__nama
    
kategori1 = Kategori()
#kategori1.set_nama("") >> errro 
kategori1.set_nama("Laptop")

print("======================================")
print("     PROPERTY METHOD KONTROL AKSES    ")
print("======================================")
print(kategori1.get_nama())
print("=========================")
#-----------------------------------------
#     PROPERTY METHOD KONTROL AKSES
#-----------------------------------------
class Kategori:
    __nama = ""  # menandakan attribute tidak bisa di akses langsung
    
    def set_nama(self, nama):
        if nama == "":
            raise ValueError("Nama Tidak Boleh Kosong")
        self.__nama = nama
        
    def get_nama(self):
        return self.__nama
    
kategori1 = Kategori()
#kategori1.set_nama("") >> errro 
kategori1.set_nama("Laptop")

print("======================================")
print("     PROPERTY METHOD KONTROL AKSES    ")
print("======================================")
print(kategori1.get_nama())
print("=========================")
#-----------------------------------------
#             PROPERTY METHOD
#-----------------------------------------
class Kategori:
    __nama = ""  # menandakan attribute tidak bisa di akses langsung
    
    @property
    def nama(self):             #berfungsi sebagai getter
        return self.__nama
    
    @nama.setter                #berfungsi sebagai setter, nama didapat dari def nama diatasnya
    def nama(self, nama):
        if nama == "":
            raise ValueError("Nama Tidak Boleh Kosong")
        self.__nama = nama
    
kategori1 = Kategori()
kategori1.nama = "Laptop"
print("======================================")
print("           PROPERTY METHOD            ")
print("======================================")
print(kategori1.nama)
print("=========================")
#============================================
