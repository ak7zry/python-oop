#------------------------------------------
# Tanpa Consctructor
#------------------------------------------

class Mahasiswa:
    nim = 0
    nama = ""
    
    def setup(self, nama, nim):
        self.nama = nama
        self.nim = nim
        
# harus panggil setup secara manual
mhs = Mahasiswa()
mhs.setup("Alice", "123456")
print("======================================")
print("            TANPA CONSTRUCTOR         ")
print("======================================")
print(mhs.nama)
print(mhs.nim)
print("======================================")

#------------------------------------------

#------------------------------------------
# Dengan Consctructor
#------------------------------------------

class Mahasiswa:
    nim = 0
    nama = ""
    
    def __init__(self, nama, nim):
        self.nama = nama
        self.nim = nim
        
mhs = Mahasiswa("Alice", "123455")
print("======================================")
print("           DENGAN CONSTRUCTOR         ")
print("======================================")
print(mhs.nama)
print(mhs.nim)
print("======================================")

#------------------------------------------

#------------------------------------------
# Consctructor dengan Validation
#------------------------------------------

class BankAccount:
    no =""
    saldo = 0
    
    def __init__(self, no, saldo=0):
        # validasi saldo
        if saldo < 0:
            raise ValueError("Saldo Tidak Boleh Negatif")

        self.no = no
        self.saldo = saldo
        
budi = BankAccount("1234566789", 1000)
# eko = BankAccount("33434343434", -1000) >> error
print("======================================")
print("    CONSTRUCTOR DENGAN VALIDATION     ")
print("======================================")
print(budi)
print("======================================")
#------------------------------------------

#------------------------------------------
#           METHOD __str__()
#------------------------------------------

class Mahasiswa:
    nim = 0
    nama = ""
    
    def __init__(self, nama, nim):
        self.nama = nama
        self.nim = nim
        
    def __str__(self):
        return f"Mahasiswa nim = {self.nim}, nama = {self.nama}"
    
mhs = Mahasiswa("Alice", "12345667")
print("======================================")
print("            METHOD __str__()          ")
print("======================================")
print(f"Info {mhs}")
print("======================================")
#------------------------------------------

#------------------------------------------
#           METHOD __eq__()
#------------------------------------------

class Mahasiswa:
    nim = 0
    nama = ""
    
    def __init__(self, nama, nim):
        self.nama = nama
        self.nim = nim
        
    def __str__(self):
        return f"Mahasiswa nim = {self.nim}, nama = {self.nama}"
    
    def __eq__(self, other):
        return self.nim == other.nim and self.nama == other.nama
    
mhs1 = Mahasiswa("Alice", "12345667")
mhs2 = Mahasiswa("Alice", "12345667")
print("======================================")
print("            METHOD __str__()          ")
print("======================================")
print(mhs1 == mhs2) #True
print("======================================")
#------------------------------------------