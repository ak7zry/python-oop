================================================================================================================
                                        OBJECT ORIENTED PROGRAMMING (OOP)
================================================================================================================
----------------------------------------------------------------------------------------------------------------
^^ Obejct-Oriented Programming : paradigma programming yang mengorganisir code berdsarakan objects dan classes
^^ OOP : 
   >> Karakteristik >> Attributes (variabel dalam object)
   >> Kemampuan     >> Methods (functions dalam object)
----------------------------------------------------------------------------------------------------------------

===============================================
                KEUNTUNGAN OOP
===============================================
-----------------------------------------------
^^ Data dan behavior tergabung dalam satu unit
^^ Lebih mudah dipahami dan maintenance
^^ Reusable - bisa buat multiple instances
^^ Data Protection - tidak mudah corrupt
^^ Scalable untuk sistem yang kompleks
-----------------------------------------------

==================================================================================================
                                4 PILAR OBJECT-ORIENTED PROGRAMMING
==================================================================================================
--------------------------------------------------------------------------------------------------
^^ Encapsulation (Pembungkusan) :
   - Menggabungkan data dan methods dalam satu unit(class) dan menyembunyikan detail implementasi
   - Mengapa Penting ??
     >> Data Protection   : Mencegah Data diubah sembarangan
     >> Data Validation   : Memastikan Data selalu dalam kondisi valid
     >> Interface Control : Menentukan bagaimana data boleh diakses
     >> Maintenance       : Mudah mengubah internal implementasi
     >> Security          : menyembunyikan detail sensitif
     ---------------------------------------
     class Akunbank:
         __no = ""
         __saldo = 0

         def __init__(self, no):
            self.__no = no

         def get_saldo(self):
            return self.__saldo

         def topup(self, amount):
            self.__saldo += amount

         def cashout(self, amount):
            if amount > self.__saldo:
               raise ValueError("Saldo Tidak Cukup")
            self.__saldo = amount
      
      eko_akun = Akunbank("eko)
      eko_akun.topup(100000)
      print(eko_akun.get_saldo)
      eko_akun.cashout(2000000)
      print(eko_akun.get_saldo)
     ---------------------------------------
^^ Inheritance (Pewarisan)      :
   ----------------------------------------------------------------------------------------------------------------------
   - Membuat class baru berdsarakan class yang sudah ada
   - Child class mewarisi properties dan methods dari parent class/superclass dan bisa menambah / mengubah functionality
   - Keuntungan :
     >> Code Reuse       - tidak menulis ulang kode yang sama
     >> Consistency      - Interface/blueprint yang sama antar class yang berelasi
     >> Maintainability  - Mengubah parent class berefek ke semua children class
     >> Extensibility    - Mudah menambah tipe baru tanpa ubah terlalu banyak kode
     >> Polymorphism     - Memperlakukan object yang berbeda dengan interface/blueprint yang sama
   ----------------------------------------------------------------------------------------------------------------------
   ------------------------------------
   #class parent
      class Kendaraan:
         def __init__(self, merek, tahun):
            self.merek = merek
            self.tahun = tahun
            
         def info(self):
            return f"Merek : {self.merek}, Tahun {self.tahun}"
         
         def nyalakan(self):
            print(f"{self.merek} dinyalakan")
            
      #class child Mobil
      class Mobil(Kendaraan):     #(Kendaraan) >> class parent
         
         def klason(self):
            print(f"Mobil {self.info()} Memiliki Klakson")
            
      avanza = Mobil("Avanza", 2019)
      avanza.nyalakan()
      avanza.klason()

      #class child Motor
      class Motor(Kendaraan):
         
         def klason(self):
            print(f"Motor {self.info()} Tidak Memiliki Klakson")
            
      scopy = Motor("Scoopy", 2024)
      scopy.nyalakan()
      scopy.klason()
   ------------------------------------
   ----------------------------------------------------------------------------------
                           FUNCTION SUPER() - AKSES PARENT CLASS
   ----------------------------------------------------------------------------------
   >> super() digunakan untuk akses methods dan attribute dari parent class
   >> super() digunakan untuk memanggil contructor (__init__) di parent class
   -------------------------------------------------------------------------------------------------------------------
                                             METHOD OVERRIDING
   -------------------------------------------------------------------------------------------------------------------
   >> Mendefinisikan ulang method parent di child class dengan implementasi berbeda
   >> Saat melakukan method overriding, jika ingin memanggil method parent class yang sama bisa memanfaatkan super().
   -------------------------------------------------------------------------------------------------------------------
   ----------------------------------------------------------------------------------
                              MULTILEVEL INHERITANCE
   ----------------------------------------------------------------------------------
   >> Class bisa inherit dari clas yang juga sudah inherit (inheritance chain)
   >> Tidak ada batasan untuk inheritance
   >> Terlalu banyak level pewarisan akan sulit untuk maintenance dan kode akan sulit dibaca
   ------------------------------
   class Karyawan:
      def __init__(self, nama, gaji):
         self.nama = nama
         self.gaji = gaji

   class KaryawanTetap(Karyawan):
      Pass
   
   class Manager(KaryawanTetap):
      Pass
   
   class VicePresident(Manager):
      Pass
   ------------------------------
   ----------------------------------------------------------------------------------
                     MULTIPLE INHERITANCE [TIDAK DIREKOMENDASIKAN]
   ----------------------------------------------------------------------------------
   >> Pewarisan lebih dari satu kadang bisa berbahaya jika terjadi diamond problem
   >> Sebisa mungkin jika tidak butuh pewarisan lebih dari satu class jangan lakukan
   ------------------------------------------
   class BisaBerenang:
      def berenang(self):
         print("Bisa Berenang")
   
   class BisaBerlari:
      def berlari(self):
         print("Bisa Berlari")
   
   class Atlit(BisaBerenang, BisaBerlari):
      def __init__(self, nama):
         self.nama = nama

   eko = Atlit("eko")
   eko.Berenang()
   eko.Berlari()
   ------------------------------------------
            >>  DIAMOND PROBLEM  <<
   ------------------------------------------
   Class A (parent)
   Class B (child A)
   Class C (child A)
   Class D (child B dan C)
   bentuk relasi 4 class tersebut akan terjadi diamond problem, contoh gambar :
   ----------------------------------------------------------------------------------
                                     -----------
                                       Class A
                                     -----------
                                      +method()
                                     -----------
                                    
      -------------------------                        -------------------------                             
              Class B                                            Class C
      -------------------------                        -------------------------
      +method override A.method                        +method override A.method
      -------------------------                        -------------------------

                                     -----------
                                       Class D
                                     -----------
   ----------------------------------------------------------------------------------
   NOTE : BEST PRACTICES UNTUN INHERITANCE
   ----------------------------------------------------------------------------------
   ^^ Selalu panggil super().__init__() dalam contructor
   ^^ Hanya override methods yang butuh behavior berbeda
   ^^ Gunakan isinstance() untuk type checking 
   ^^ Level inheritance tidak terlalu dalam (max 3-4 level)
   ^^ Jangan override tanpa alasan yang jelas
   ^^ Jangan buat inheritance hierarki yang terlalu kompleks
   ^^ Jangan multiple inheritance kecuali benar-benar diperlukan
   ----------------------------------------------------------------------------------

^^ Polymorphism (Banyak Bentuk) :
   - objects yang berbeda bisa merespons method call yang sama dengan cara berbeda
   ----------------------------------------------------------------------------------------------------
   KONSEP DASAR POLYMORPHISM
   ----------------------------------------------------------------------------------------------------
   >> Method overriding : subclass bisa override method dari parent class dengan implementasi berbeda
   >> Duck Typing
   >> Python tidak pedul tipe object, yang penting object punya method yang dibutuhkan
   ----------------------------------------------------------------------------------------------------
   --------------------------------------------------------------------------------
   OPERATOR OVERLOADING
   --------------------------------------------------------------------------------
   Python memungkinkan override operators (+,-,*, ==, dll) dengan meagic methods :
   >> __add__  : +
   >> __sub__  : -
   >> __mul__  : *
   >> __eq__   : ==
   >> __lt__   : <
   >> __le__   : <=
   >> __gt__   : >
   >> __ge__   : >=
   >> __ne__   : !=
   --------------------------------------------------------------------------------
   --------------------------------------------------------------------------------
   POLYMORPHISM DENGAN INREFACE (ABSTRACT BASE CLASS / KONSEP ABC)
   --------------------------------------------------------------------------------
   ^^ Konsep class yang method nya abstract dan belum ada implementasi
   ^^ Dengan ini subclass dipaksa untuk implementasi dari method yang ada di parent class
   ^^ @abstractmethod : tanda sebagai method abstract
   --------------------------------------------------------------------------------
   --------------------------------------------------------------------------------
   KAPAN MENGGUNAKAN POLYMORPHISM
   --------------------------------------------------------------------------------
   ^^ Multiple classes dengan interface yang sama tapi behavior berbeda
   ^^ Butuh flexibilitas untuk menangani tipe yang berbeda dengan cara yang sama
   ^^ Contoh :
      && Sistem Pembayaran (Credit Card, Bank Transfer, E-Wallet)
      && Format file (PDF, Word, Excel readers)
      && Jembatan ke sistem basis data (MySQL, PostgreSQL, SQLite)
      && Karakter game dengan kemampuan bisa berbeda-beda
      && Sistem notifikasi (Email, SMS, Push notifikasi)
   --------------------------------------------------------------------------------

^^ Abstraction (Abstraksi)      :
   - Menyembuniykan complexity dan hanya menampilkan interface yang penting
--------------------------------------------------------------------------------------------------

=======================================================
                 REAL-WORLD ANALOGIES
=======================================================
-------------------------------------------------------
Pabrik Mobil
>> Class      : Blueprint/cetakan mobil
>> Object     : Mobil yang di produksi dari blueprint
>> Attributes : Warna, mesin, roda
>> Methods    : Maju, mundur, klakson
-------------------------------------------------------

==========================================================================================
                                       CLASS DAN OBJECT
==========================================================================================
------------------------------------------------------------------------------------------
^^ Class     : blueprint / template untuk membuat objects
^^ Object    : 
   - instance dari class >> hasil "produksi" dari blueprint class
   - Setiap class memiliki data dan behavior yang sama strukturnya, tapi value bisa beda
^^ Atributes : variabel yang menyimpan data dalam object
------------------------------------------------------------------------------------------

==========================================================================================
                                    CLASS ATTRIBUTE
==========================================================================================
-------------------------------------------------------------------------------------------------------------------------------------------------------------------------
^^ Instance Attributes : hanya akan ada di object hasil dari instansiasi dari class dan tidak akan ada di object lain walaupun dari class yang sama
^^ Jika ingin membuat atribut secara default ada di semua object hasil instansiasi >> perlu membuat Class Attributes yaitu atribut yang di definisakn di dalam classnya
-------------------------------------------------------------------------------------------------------------------------------------------------------------------------

==========================================================================================================================================================
                                                                     CLASS DENGAN METHODS
==========================================================================================================================================================
----------------------------------------------------------------------------------------------------------------------------------------------------------
Methods : 
- Functions yang berada dalam class dan bisa dipanggi oleh object
- parameter self (WAJIB) >> parameter yg menunjukkan object tersebut / object yang sedang memanggil method
   -----------------------------------------------
   class Mahasiswa:
      nim = 0
      nama = ""

      def kenal(self):
         print(f"Halo nama saya {self.nama}")
   mahasiswa = Mahasiswa()
   mahasiwa.nama = "Arya"
   mahasiswa.kenal()
   -----------------------------------------------
- Parameter di method tidak hanya "self", ada parameter lain seperti function biasanya, semua yang bisa dilakukan di function bisa dilakukan di method
   -----------------------------------------------
   class Mahasiswa:
      nim = 0
      nama = ""

      def kenal(self):
         print(f"Halo nama saya {self.nama}")

      def hello(self, nama):
         print(f"Halo {nama}, nama saya {self.nama}")
   mahasiswa = Mahasiswa()
   mahasiwa.nama = "Arya"
   mahasiswa.kenal()
   mahasiswa.hello("Budi")
   -----------------------------------------------
----------------------------------------------------------------------------------------------------------------------------------------------------------

============================================================
                     NAMING CONVENTIONS
============================================================
^^ Class Names (PascalCase)     : Huruf depan class kapital, jika dua kata digabung dengan setiap awal kata kapital
   >> Mahasiswa, MataPelajaran, KategoriBarang

^^ Method Names (snake_case)    : Huruf kecil semua, tanda hubung (_)
   >> perkenalan(), lari_ke_depan(),jalankan()

^^ Attribute Names (snake_case) : Huruf kecil semua, tanda hubung (_)
   >> nama, nama_depan, nama_belakang
============================================================

============================================================================================
                                          CONSTRUCTOR
============================================================================================
------------------------------------------------------------------------------------------
^^ method spesial yang otomatis dipanggil saat object dibuat
^^ method __init__()
^^ contructor digunakan untuk initialize (setup awal) object dengan data yang di perlukan
------------------------------------------------------------------------------------------

-----------------------------------------------------------------------------
       CONSTRUCTOR DENGAN VALIDATION
-----------------------------------------------------------------------------
^^ Bisa menambahkan validasi saat object pertama kali dibuat secara otomatis
^^ Bisa cek nilai dari parameter, jika tidak valid bisa raise error
-----------------------------------------------------------------------------

------------------------------------------------------
                  METHOD COMPARASION
------------------------------------------------------
^^ METHOD __str__()
   >> Menentukan bagaimana object ditampilkan sebagai string

^^ METHOD __eq__()
   >> Digunakan untuk membandingkan object dengn object lainnya
   >> Operator perbandingan (==) >> maka method ini yang akan di panggil

^^ METHOD __lt__(self, other)  -- lessthan
   >> untuk < (kurang dari)

^^ METHOD __gt__(self, other)  -- gratherthan
   >> untuk > (lebih dari)

^^ METHOD __le__(self, other)  -- lessequal
   >> untuk <= (kurang dari sama dengan)

^^ METHOD __ge__(self, other)  -- gratherequal
   >> untuk >= (lebih dari sama dengan)
============================================================================================

=============================================================================
                                       DECORATOR
=============================================================================
^^ Untuk membungkus / memodifikasi behavior dari function / method
^^ Simbol @ diikuti nama decorator dan ditulis diatas function/method
^^ Python meneydiakan beberapa built-in decorators untuk OOP:
   >> @staticmethod (Independet Functions) -- membuat method yang tidak perlu self atau class

      --------------------------------------------------------------------------------
      && Method yang berdiri secara Independet
      && Akses static method tidak perlu menggunakan object, langsung gunakan class
      && Tidak bisa Akses class Attribute / instance Attribute
      && Membuat static method tambahkan decorator @staticmethod pada method class
      --------------------------------------------------------------------------------
      -----------------------------------------
      class Matematika:

         @staticmethod
         def tambah(a,b):
            return a + b

      result = Matematika.tambah(10,20)
      print(result)
      -----------------------------------------

   >> @classmethod  -- membuat method yang menerima class sebagai parameter

      -------------------------------------------------------------------------------------
      && Method yang menerima class sebagai parameter pertama
      && Berguna untuk factory method / operasi yang berhubungan dengan class itu sendiri
      && Bisa akses class attribute, tapi tidak bisa akses instance attribute
      -------------------------------------------------------------------------------------
      -------------------------------------
      class akunbank:
         no = ""
         saldo = 0
         aktif = True

         def __init__(self, no, saldo=0):
            self.no = no 
            self. saldo = saldo
         
         @classmethod
         def disabled(cls, no, saldo=0):
            result = cls(no, saldo)
            result.aktif = False
            return result
      -------------------------------------      
   >> @property     -- membuat method yang bisa diakses seperti Attributes

      ---------------------------------------------------------------------------------------------------------
      && Di Python terbaru ada fitur bernama property decorator dimana bisa menandai function sebagi setter dan getter menggunakan decorator @property
      && Salah satu kekurangan menggunakan attribute tidak bisa mengontrol nilai yang dimasukkan / didapatkan
      && Menggunakan functions maka dapat dilakukan karena bisa memvalidasi nilai dulu di function
      && Banyak yang menggunakan method setter dan getter untuk mengontrol akses ke attribute
      ---------------------------------------------------------------------------------------------------------
      --------------------------------------
                  PROPERTY METHOD
      --------------------------------------
      class Kategori:
         _nama = ""

         @property
         def nama(self):
            return self._nama

         @name.setter
         def nama(self, nama):
            if nama == "":
               raise ValueError("Nama Tidak Boleh Kosong)
            self._nama = nama

      kategori1 = Kategori()
      kategori1.nama = "Laptop"
      print(kategori1.nama)
      --------------------------------------
               PROPERTY KONTROL AKSES
      --------------------------------------
      class Kategori:
         _nama = ""       >> diberi tanda (_) untuk menandakan bahwa ini attribute tidak bisa di akses langsung

         def set_nama(self, nama):
            if nama == "":
               raise ValueError("Nama Tidak Boleh Kosong")
            self._nama = nama

         def get_nama(self):
            return self._nama

      kategori1 = Kategori()
      kategori1.set_nama("Laptop)
      print(kategori1.get_nama())
      --------------------------------------
^^ Kapan menggunakan masing - maisng method 
   >> instance method : ketika butuh akses ke instance (object) data
   >> class method    : untuk factory method(method untuk pembuatan instance object) atau operasi class level
   >> static method   : untuk utility functions yang berhubungan dengan class tapi tidak butuh instance/class data 
=============================================================================

=============================================================================
                         ACCESS MODIFIERS DALAM PYTHON
=============================================================================
^^ Python menggunakan NAMING CONVENTIONS untuk menandai level akses:
   1. Public Attribute (default) >> bisa diakses dari mana saja , tidak ada proteksi
      -----------------------
      class Mahasiswa:
         nama = ""
         nim = 0
      -----------------------
   2. Protected Attributes >> Single Underscore(_), menandakan attribute ini untuk internal use class dan subclass
      -----------------------
      class akunbank:
         _noakun = ""
      -----------------------
   3. Private Attributes >> Double Underscore(__), Python akan melakukan name mangling (pengubahan nama attribute dari luar) sehingga attribute sulit diakses
      -----------------------
      class barang:
         __harga = 0
      -----------------------
=============================================================================

==========================================================================
                              TYPE CHECKING
==========================================================================
^^ isinstance(value, type) >> cek tipe object
^^ True jika Classnya adalah Type tersebut / Sub Class dari type tersebut
^^ False jika bukan Class / Sub Class dengan type tersebut
-------------------------------------
eko = Karyawan("Eko", 100000000)
print(isinstance(eko, Karyawan))
-------------------------------------
==========================================================================