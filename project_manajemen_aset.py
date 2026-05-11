
#class parent
class Aset:
    def __init__(self, kode, nama, harga):
        self.kode = kode
        self.nama = nama
        self.harga = harga
        
class Kendaraan(Aset):
    def __init__(self, kode, nama, harga, stnk, tahun):
        super().__init__(kode, nama, harga)
        self.stnk = stnk
        self.tahun = tahun
        
class Elektronik(Aset):
    def __init__(self, kode, nama, harga, serial_number):
        super().__init__(kode, nama, harga)
        self.serial_number = serial_number
        
class TanahBangunan(Aset):
    def __init__(self, kode, nama, harga, sertifikat, njop, luas):
        super().__init__(kode, nama, harga)
        self.sertifikat = sertifikat
        self.njop = njop
        self.luas = luas
        
class DaftarAset:
    def __init__(self):
        self.daftar_aset = []
        
    #method
    def tambah_aset(self, aset):
        self.daftar_aset.append(aset)
        
    def ambil_aset(self, kode):
        for aset in self.daftar_aset:
            if aset.kode == kode:
                return aset
        return None
    
    def hapus_aset(self, kode):
        for i, aset in enumerate(self.daftar_aset):
            if aset.kode == kode:
                del self.daftar_aset[i]
                return True
        return False
        
        
class AppManajemen:
    def __init__(self):
        self.daftar_aset = DaftarAset()
        
    
    def run(self):
        while True:
            print("=================================")
            print("   SILAHKAN PILIH MENU BERIKUT   ")
            print("=================================")
            print("1. Tambah Aset")
            print("2. Lihat Daftar Aset")
            print("3. Keluar")
            print("=================================")
            
            pilih = int(input("Pilih Menu: "))
            
            if pilih == 1:
                self.run_tambah_aset()
            elif pilih == 2:
                self.run_lihat_daftar_aset()
            elif pilih == 3:
                exit()
            
    def run_tambah_aset(self):
        while True:
            print("=================================")
            print("   SILAHKAN PILIH MENU BERIKUT   ")
            print("=================================")
            print("1. Tambah Kendaraan")
            print("2. Tambah Elektronik")
            print("3. Tambah Tanah Bangunan")
            print("4. Keluar")
            print("=================================")
            
            pilih = int(input("Pilih Menu: "))
            
            if pilih == 1:
                self.run_tambah_aset_kendaraan()
            elif pilih == 2:
                self.run_tambah_aset_elektronik()
            elif pilih == 3:
                self.run_tambah_aset_tanah_bangunan()
            elif pilih == 4:
                self.run()
            
    def run_tambah_aset_kendaraan(self):
        print("-----------------------------")
        print("    Tambah Aset Kendaraan    ")
        print("-----------------------------")
        kode = input("Kode: ")
        nama = input("Nama: ")
        harga = input("Harga: ")
        stnk = input("STNK: ")
        tahun = input("Tahun: ")
        
        aset_kendaraan = Kendaraan(kode, nama, harga, stnk, tahun)
        self.daftar_aset.tambah_aset(aset_kendaraan)
        print("\n** Aset Kendaraan Berhasil Ditambahkan!**\n")
        self.run_lihat_daftar_aset()
        
    def run_tambah_aset_elektronik(self):
        print("------------------------------")
        print("    Tambah Aset Elektronik    ")
        print("------------------------------")
        kode = input("Kode: ")
        nama = input("Nama: ")
        harga = input("Harga: ")
        serial_number = input("Serial Number: ")
        
        aset_elektronik = Elektronik(kode, nama, harga, serial_number)
        self.daftar_aset.tambah_aset(aset_elektronik)
        print("\n** Aset Elektronik Berhasil Ditambahkan!**\n")
        self.run_lihat_daftar_aset()
        
    
    def run_tambah_aset_tanah_bangunan(self):
        print("----------------------------------")
        print("    Tambah Aset Tanah Bangunan    ")
        print("----------------------------------")
        kode = input("Kode: ")
        nama = input("Nama: ")
        harga = input("Harga: ")
        sertfikat = input("Sertifikat: ")
        njop = input("NJOP: ")
        luas = input("Luas: ")
        
        aset_tanah_bangunan = TanahBangunan(kode, nama, harga, sertfikat, njop, luas)
        self.daftar_aset.tambah_aset(aset_tanah_bangunan)
        print("\n** Aset Tanah Dan Bangunan Berhasil Ditambahkan!**\n")
        self.run_lihat_daftar_aset()
        
           
    def run_lihat_daftar_aset(self):
        for aset in self.daftar_aset.daftar_aset:
            if isinstance(aset, Kendaraan):
                print("------------------")
                print("  Aset Kendaraan  ")
                print("------------------")
                print("Kode:" , aset.kode)
                print("Nama:" , aset.nama)
                print("Harga:" , aset.harga)
                print("STNK:" , aset.stnk)
                print("Tahun:" , aset.tahun)
                
            elif isinstance(aset, Elektronik):
                print("-------------------")
                print("  Aset Elektronik  ")
                print("-------------------")
                print("Kode:" , aset.kode)
                print("Nama:" , aset.nama)
                print("Harga:" , aset.harga)
                print("Serial Number:" , aset.serial_number)
                
            elif isinstance(aset, TanahBangunan):
                print("-----------------------")
                print("  Aset Tanah Bangunan  ")
                print("-----------------------")
                print("Kode:" , aset.kode)
                print("Nama:" , aset.nama)
                print("Harga:" , aset.harga)
                print("Sertifikat:" , aset.sertifikat)
                print("NJOP:" , aset.njop)
                print("Luas:" , aset.luas)
                
        print("-----------------------")
        print("       PILIH MENU      ")
        print("-----------------------")
        print("1. Ubah Data")
        print("2. Hapus Data")
        print("3. Kembali")
        
        pilih = int(input("Pilih Menu: "))
        
        if pilih == 1:
            self.run_ubah_data()
        elif pilih == 2:
            self.run_hapus_data()
        elif pilih == 3:
            self.run()    
            
    def run_hapus_data(self):
        kode = input("Kode: ")
        if self.daftar_aset.hapus_aset(kode):
            print("Aset Berhasil DIhapus!!")
        else:
            print(f"Aset dengan Kode : {kode}, Tidak Ditemukan!!")
        
        
            
    def run_ubah_data(self):
        kode = input("Kode: ")
        aset = self.daftar_aset.ambil_aset(kode)
        
        if aset is None:
            print(f"Aset Dengan Kode : {kode}, Tidak Ditemukan!!")    
        else:
             if isinstance(aset, Kendaraan):
                  nama = input("Nama: ") 
                  harga = input("Harga: ") 
                  stnk = input("STNK: ") 
                  tahun = input("Tahun: ") 
                  
                  aset.nama = nama
                  aset.harga = harga
                  aset.stnk = stnk
                  aset.tahun = tahun
                  
                  print("Aset Data Kendaran Berhasil DIubah!!")
    
if __name__ == "__main__":
    app = AppManajemen()
    app.run()
    print("Selesai")