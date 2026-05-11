#=======================================================
#                    INHERITANCE
#=======================================================

#class parent
class Kendaraan:
    def __init__(self, merek, tahun):
        self.merek = merek
        self.tahun = tahun
        
    def info(self):
        return f"Merek : {self.merek}, Tahun {self.tahun}"
    
    def nyalakan(self):
        print("====================================================")
        print("                   INHERITANCE                      ")
        print("====================================================")
        print(f"{self.merek} dinyalakan")
        
#class child Mobil
class Mobil(Kendaraan):     #(Kendaraan) >> class parent
    
    #function super - akses parent class
    def __init__(self, merek, tahun, jumlah_roda):
        super().__init__(merek, tahun)  # untuk akses __init__ di parent class
        self.jumlah_roda = jumlah_roda
    
    def klason(self):
        print(f"Mobil {self.info()} Memiliki Klakson")
        
avanza = Mobil("Avanza", 2019, 4)
avanza.nyalakan()
avanza.klason()
print(avanza.jumlah_roda)

#class child Motor
class Motor(Kendaraan):
    
    def klason(self):
        print(f"Motor {self.info()} Tidak Memiliki Klakson")
   
    #method overriding
    def nyalakan(self):
        print(f"{self.merek} dinyalakan otomatis")
        print("====================================================")
        #return super().nyalakan()   
     
scopy = Motor("Scoopy", 2024)
scopy.nyalakan()  # memanggil def dalam class motor bukan class kendaraan
scopy.klason()
#---------------------------------------------------------------------------
#=======================================================
#                MULTILEVEL INHERITANCE
#=======================================================
class Karyawan:
    def __init__(self, nama, gaji):
        self.nama = nama
        self.gaji = gaji

class KaryawanTetap(Karyawan):
    pass
   
class Manager(KaryawanTetap):
    pass
   
class VicePresident(Manager):
    pass
#---------------------------------------------------------------------------
# ==================================================================================
#                      MULTIPLE INHERITANCE [TIDAK DIREKOMENDASIKAN]
# ==================================================================================

class BisaBerenang:
    def berenang(self):
        print("====================================================")
        print("  MULTIPLE  INHERITANCE [TIDAK DIREKOMENDASIKAN]    ")
        print("====================================================")
        print("Bisa Berenang")
   
class BisaBerlari:
    def berlari(self):
        print("Bisa Berlari")
        print("====================================================")
   
class Atlit(BisaBerenang, BisaBerlari):
    def __init__(self, nama):
        self.nama = nama

eko = Atlit("eko")
eko.berenang()
eko.berlari()
#---------------------------------------------------------------------------
# =============================
#        DIAMOND PROBLEM
# =============================

class A:
    def method(self):
        return "Method from A"
    
class B(A):
    def method(self):
        return "Method from B"
    
class C(A):
    def method(self):
        return "Method from C"
    
class D(B,A):
    pass

#  python menggunakan Method Resolution Order(MRO)
d = D()
print("=============================")
print("       DIAMOND PROBLEM       ")
print("=============================")
print(d.method()) # keluar method dari B >> class D dimulai B, A
print("=============================")
#---------------------------------------------------------------------------
# =============================
#         TYPE CHECKING
# =============================

eko = Karyawan("Eko", 1000000)
budi = KaryawanTetap("Budi", 3000000)
tama = Manager("Tama", 7000000)
yono = VicePresident("Yono", 11000000)

print("======================")
print("    TYPE CHECKING"     )
print("======================")
print(isinstance(eko, Karyawan))  # True
print(isinstance(budi, Karyawan)) # True 
print(isinstance(tama, Karyawan)) # True
print(isinstance(yono, Karyawan)) # True
#---------------------------------------------------------------------------