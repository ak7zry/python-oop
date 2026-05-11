import json

class Warga:
    """Kelas untuk merepresentasikan data satu individu warga."""
    def __init__(self, nik, nama, alamat, status, pekerjaan):
        self.nik = nik
        self.nama = nama
        self.alamat = alamat
        self.status = status
        self.pekerjaan = pekerjaan

    def __str__(self):
        """Representasi string untuk mencetak objek Warga."""
        return (
            f"NIk      : {self.nik}\n"
            f"Nama     : {self.nama}\n"
            f"Alamat   : {self.alamat}\n"
            f"Status   : {self.status}\n"
        )


class SistemRT:
    """Kelas untuk mengelola daftar warga dan fungsionalitas sistem."""
    def __init__(self, nama_rt="RT 001/RW 001"):
        self.nama = nama_rt
        self.daftar_warga = [] # List untuk menampung objek Warga

    def muat_data_json(self, nama_file="data_warga.json"):
        """
        Membaca data dari file JSON dan memuatnya sebagai objek Warga 
        ke dalam self.daftar_warga.
        """
        print(f"Mencoba memuat data dari {nama_file}...")
        try:
            with open(nama_file, 'r') as file:
                # 1. Membaca seluruh konten file JSON
                data_json = json.load(file) 
                
                # 2. Iterasi melalui setiap dictionary dalam data JSON
                for data_warga in data_json:
                    # 3. Membuat objek Warga baru dari data dictionary
                    warga_baru = Warga(
                        nik=data_warga['nik'],
                        nama=data_warga['nama'],
                        alamat=data_warga['alamat'],
                        status=data_warga['status'],
                        pekerjaan=data_warga['pekerjaan']
                    )
                    # 4. Menambahkan objek Warga ke daftar
                    self.daftar_warga.append(warga_baru)
                    
            print(f"✅ Data dari {len(self.daftar_warga)} warga berhasil dimuat!")
            return True
            
        except FileNotFoundError:
            print(f"❌ ERROR: File '{nama_file}' tidak ditemukan. Pastikan file ada di direktori yang sama.")
            return False
        except json.JSONDecodeError:
            print(f"❌ ERROR: Gagal membaca file JSON. Periksa format file '{nama_file}'.")
            return False
        except KeyError as e:
            print(f"❌ ERROR: Data JSON kehilangan kunci yang diperlukan: {e}")
            return False
class menu:
    while True:
        print("---------------------------------------------------------")
        print("Data Warga | Ubah Data | Surat |                 | LogOut")
        print("---------------------------------------------------------")
        print()
        print(  "Selamat Datang Disitem Pencatatan Warga RT 001 RW 001"  )

class login:
    pass
# --- DEMO PENGGUNAAN ---
if __name__ == "__main__":
    
    # 1. Inisialisasi sistem
    sistem = SistemRT("RT 001 / RW 001, Kelurahan Anggrek")

    # 2. Muat data dari file JSON
    if sistem.muat_data_json():
        
        print("-----------------------------------")
        print("      Daftar Warga yang Dimuat     ")
        print("-----------------------------------")
        # 3. Cetak data warga yang sudah menjadi objek Python
        for warga in sistem.daftar_warga:
            print(warga) 
            
        