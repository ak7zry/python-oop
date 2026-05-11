##==========================================================
##                     CLASS DAN OBJECT
##==========================================================

## CATATAN : 
#  - Penamaan Class diawali huruf Kapital 
#  - pass >> digunakan jika tidak ingin isi data dulu
#---------------------------------------------------------------


#-------------------------------------------------
#  Instance Atrribute (atribut menempel object)
#-------------------------------------------------

## tanpa definisi didalam class:
print("-------------------------------------------------")
print("  Instance Atrribute (atribut menempel object)   ")
print("-------------------------------------------------")
class Kampus:
    pass
class Mahasiswa:
    pass
    
kampus1 = Kampus()
kampus2 = Kampus()
     
print(type(kampus1))
print(type(kampus2))

mahasiswa1 = Mahasiswa()
mahasiswa1.nim = 123456
mahasiswa1.nama = "Arya"
print(f"Nim Mahasiswa  : {mahasiswa1.nim}")
print(f"Nama Mahasiswa : {mahasiswa1.nama}")

mahasiswa2 = Mahasiswa()
mahasiswa2.nim = 123457
mahasiswa2.nama = "Budi"
    
print(f"Nim Mahasiswa  : {mahasiswa2.nim}")
print(f"Nama Mahasiswa : {mahasiswa2.nama}") 
print("-------------------------------------------------")

# definisi dalam Class :
print("----------------------------------------------------------")
print("                   DEFINISI DALAM CLASS                   ")
print("----------------------------------------------------------")
class Kampus:
    nama = ""
    alamat = ""
class Mahasiswa:
    nim = 0
    nama = ""   
    
kampus1 = Kampus()
print(f"Nama Kampus: {kampus1.nama}")
print(f"Alamat Kampus: {kampus1.alamat}")
kampus2 = Kampus()
print(f"Nama Kampus: {kampus2.nama}")
print(f"Alamat Kampus: {kampus2.alamat}")

mahasiswa1 = Mahasiswa()
print(f"Nim Mahasiswa  : {mahasiswa1.nim}")
print(f"Nama Mahasiswa : {mahasiswa1.nama}")

mahasiswa2 = Mahasiswa()
print(f"Nim Mahasiswa  : {mahasiswa2.nim}")
print(f"Nama Mahasiswa : {mahasiswa2.nama}")
print("-------------------------------------------------")

# CLASS DENGAN METHOD:
print("----------------------------------------------------------")
print("                   CLASS DENGAN METHOD                    ")
print("----------------------------------------------------------")
    
class Mahasiswa:
    nim = 0
    nama = ""

    def kenal(self):
        print(f"Halo nama saya {self.nama}")
        
    def hallo(self, nama):
        print(f"Halo {nama}, Nama Saya {self.nama}")
         
mahasiswa = Mahasiswa()
mahasiswa.nama = "Arya"
mahasiswa.kenal()
mahasiswa.hallo("Budi")    
print("-------------------------------------------------")
    