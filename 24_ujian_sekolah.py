#==========================================================================
#                        APLIKASI UJIAN SEKOLAH
#==========================================================================
#--------------------------------------------------------------------------
#                                  RULE
#--------------------------------------------------------------------------
# ^^ MEMBACA SOAL DARI FILE
# ^^ MENGACAK SOAL UJIAN
# ^^ MENAGCAK POSISI JAWABAN
# ^^ TAMPIL HASIL SCORE
#--------------------------------------------------------------------------

#-------------------------------------------
# menampilkan soal di file bank_soal.txt
#-------------------------------------------
# file = open("bank_soal.txt", "r")

# soal_asli =[]
# for line in file:
#     soal_asli.append(line.strip())
#     print(line.strip())   
#-------------------------------------------

#----------------------------------------------------------------------------------------------------------------------------------------------
# MATEMATIKA
#----------------------------------------------------------------------------------------------------------------------------------------------
         
def ambil_soal():
    soal_asli = []
    with open("bank_soal.txt", "r") as file:
        for line in file:
            soal_asli.append(line.strip())
    return soal_asli
#----------------------------------------------------------------------------------------
#Tampilkan soal : diambil dari ambil_soal() disimpan variabel soal_asli
# soal_asli = ambil_soal()
# print(soal_asli)
#----------------------------------------------------------------------------------------

#-----------------------------------------------------------------------------------------------------------
#  menampilkan soal + jawaban benar dalam bentuk list >> nantinny akan di modif dalam bentuk def buat_soal()
#------------------------------------------------------------------------------------------------------------
# soal_asli = ambil_soal()
#     # print(soal_asli) >> tampil soal di bank_soal.txt
# for soal in soal_asli:
#         data = soal.split("|")
#         pertanyaan = data[0]
#         semua_jawaban = data[1]
#         jawaban = semua_jawaban.split(",")
#         jawaban_benar = jawaban[0]
        
#         #tampikan soal + jawaban benar
#         print("Pertanyaan", pertanyaan)
#         print("Jawaban", semua_jawaban)
#         print("jawaban benar", jawaban_benar)
#---------------------------------------------------------------------------------------------------------------------
def buat_soal():
    soal_asli = ambil_soal()
    # acak soal yg sudah dalam bentuk list
    import random
    random.shuffle(soal_asli) #shuffle untuk acak data dalam list
    
    soal_ujian = []
    for i in range(10):
        soal = soal_asli[i]        # ambil soal >> pertanyaan|jawaban1, jawaban2, jawaban3,jawaban4
        data = soal.split("|")     # list >> [pertanyaan, "jawaban1,jawaban2,jawaban3,jawaban4"]
             
        pertanyaan = data[0]       # pertanyaan
        semua_jawaban = data[1]    # string >> "jawaban1,jawaban2,jawaban3,jawaban4"
        
        jawaban = semua_jawaban.split(",")      # ["jawaban1", "jawaban2", "jawaban3", "jawaban4"]
        jawaban_benar = jawaban[0]              # "jawaban1"
        random.shuffle(jawaban)                 # acak jawaban1 >> pindah posisi acak
        
        # append data dictionary
        soal_ujian.append({
            "pertanyaan" : pertanyaan,
            "jawaban" : jawaban,
            "jawaban_benar" : jawaban_benar
        })
        
    return soal_ujian

def ujian():
    print("==================================================")
    print("                  SOAL MATEMATIKA                 ")
    print("==================================================")
    soal_ujian = buat_soal()
    opsi = ["A", "B", "C", "D"]   # membuat pilihan ganda >> index 0,1,2,3
    
    # variable untuk menyimpan inputan user
    jawaban_benar = 0
    jawaban_salah = 0
    
    for i in range(len(soal_ujian)):
        soal = soal_ujian[i]
        print("pertanyaan", i + 1, ":", soal["pertanyaan"])
        print("jawaban:")
        
        
        for j in range(len(soal["jawaban"])):
            jawaban = soal["jawaban"][j]
            print(opsi[j], ".",jawaban )
        
        try:
            jawaban_user = input("Pilih Jawaban (A/B/C/D): ").upper()
            jawaban_user_index = opsi.index(jawaban_user)   # mencari tahu jawaban user index ke berapa
            jawaban_asli_user = soal["jawaban"][jawaban_user_index]
        except:
            print("Input Tidak Sesuai!!, Silahkan Input Ulang Sesuai Format [A/B/C/D]")
            break
        else:   
            if jawaban_asli_user == soal["jawaban_benar"]:
                print("Jawaban Benar")
                jawaban_benar += 1
            else:
                print("Jawaban Salah")
                jawaban_salah += 1 
                
    print("==================================================")
    print("                    Hasil Ujian                   ")
    print("==================================================")
    print("Jawaban Benar:", jawaban_benar)
    print("Jawaban Salah:", jawaban_salah)
    print("Hasil Ujian:", jawaban_benar / (jawaban_benar + jawaban_salah) * 100, "%")
    print("==================================================")
    print(input("Silahkan Tekan Enter Untuk Kembali Ke Menu: "))
# ujian()
#----------------------------------------------------------------------------------------------------------------------------------------------

#----------------------------------------------------------------------------------------------------------------------------------------------
# BAHASA INDONESIA
#----------------------------------------------------------------------------------------------------------------------------------------------
def ambil_soal_indo():
    soal_asli_indo = []
    with open("soal_indo.txt", "r") as file:
        for line in file:
            soal_asli_indo.append(line.strip())
    return soal_asli_indo

def buat_soal_indo():
    soal_asli_indo = ambil_soal_indo()
    #acak soal yang sudah ada dlam bentuk list
    import random
    random.shuffle(soal_asli_indo)
    
    soal_ujian_indo = []
    for a in range(10):
        soal = soal_asli_indo[a]
        data = soal.split("|")
        
        pertanyaan = data[0]
        semua_jawaban = data[1]
        
        jawaban = semua_jawaban.split(",")
        jawaban_benar = jawaban[0]
        random.shuffle(jawaban)
        
        #append data dictionary
        soal_ujian_indo.append({
            "pertanyaan" : pertanyaan,
            "jawaban" : jawaban,
            "jawaban_benar" : jawaban_benar
        })
    return soal_ujian_indo

def ujian_indo():
    print("==================================================")
    print("              SOAL BAHASA INDONESIA               ")
    print("==================================================")
    print()
    soal_ujian_indo = buat_soal_indo()
    opsi = ["A", "B", "C", "D"]
    
    #variabel untuk simpan input user
    jawaban_benar = 0
    jawaban_salah = 0
    
    for a in range(len(soal_ujian_indo)):
        soal = soal_ujian_indo[a]
        print("pertanyaan", a + 1, ":", soal["pertanyaan"])
        print("jawaban:")
        
        for b in range(len(soal["jawaban"])):
            jawaban = soal["jawaban"][b]
            print(opsi[b], "." ,jawaban)
            
        try:
            jawaban_user = input("Pilih Jawaban (A/B/C/D): ").upper()
            jawaban_user_index = opsi.index(jawaban_user)
            jawaban_asli_user = soal["jawaban"][jawaban_user_index]
        except:
            print("Input Tidak Sesuai!!, Silahkan Input Ulang Sesuai Format [A/B/C/D]")
            break
        else:
            if jawaban_asli_user == soal["jawaban_benar"]:
                print("Jawaban Benar")
                jawaban_benar += 1
            else:
                print("Jawaban Salah")
                jawaban_salah += 1
    print("==================================================")
    print("                    Hasil Ujian                   ")
    print("==================================================")
    print("Jawaban Benar:", jawaban_benar)
    print("Jawaban Salah:", jawaban_salah)
    print("Hasil Ujian:", jawaban_benar / (jawaban_benar + jawaban_salah) * 100, "%")
    print("==================================================")
    print(input("Silahkan Tekan Enter Untuk Kembali Ke Menu: "))
#----------------------------------------------------------------------------------------------------------------------------------------------


#----------------------------------------------------------------------------------------------------------------------------------------------
# PKN / KEWARGANEGARAAN
#----------------------------------------------------------------------------------------------------------------------------------------------
def ambil_soal_pkn():
    soal_asli_pkn = []
    with open("soal_pkn.txt", "r") as file:
        for line in file:
            soal_asli_pkn.append(line.strip())
    return soal_asli_pkn

def buat_soal_pkn():
    soal_asli_pkn = ambil_soal_pkn()
    #acak soal yang sudah ada dlam bentuk list
    import random
    random.shuffle(soal_asli_pkn)
    
    soal_ujian_pkn = []
    for a in range(10):
        soal = soal_asli_pkn[a]
        data = soal.split("|")
        
        pertanyaan = data[0]
        semua_jawaban = data[1]
        
        jawaban = semua_jawaban.split(",")
        jawaban_benar = jawaban[0]
        random.shuffle(jawaban)
        
        #append data dictionary
        soal_ujian_pkn.append({
            "pertanyaan" : pertanyaan,
            "jawaban" : jawaban,
            "jawaban_benar" : jawaban_benar
        })
    return soal_ujian_pkn

def ujian_pkn():
    print("==================================================")
    print("              SOAL KEWARGANEGARAAN                ")
    print("==================================================")
    print()
    soal_ujian_pkn = buat_soal_pkn()
    opsi = ["A", "B", "C", "D"]
    
    #variabel untuk simpan input user
    jawaban_benar = 0
    jawaban_salah = 0
    
    for a in range(len(soal_ujian_pkn)):
        soal = soal_ujian_pkn[a]
        print("pertanyaan", a + 1, ":", soal["pertanyaan"])
        print("jawaban:")
        
        for b in range(len(soal["jawaban"])):
            jawaban = soal["jawaban"][b]
            print(opsi[b], "." ,jawaban)
            
        try:
            jawaban_user = input("Pilih Jawaban (A/B/C/D): ").upper()
            jawaban_user_index = opsi.index(jawaban_user)
            jawaban_asli_user = soal["jawaban"][jawaban_user_index]
        except:
            print("Input Tidak Sesuai!!, Silahkan Input Ulang Sesuai Format [A/B/C/D]")
            break
        else:
            if jawaban_asli_user == soal["jawaban_benar"]:
                print("Jawaban Benar")
                jawaban_benar += 1
            else:
                print("Jawaban Salah")
                jawaban_salah += 1
    print("==================================================")
    print("                    Hasil Ujian                   ")
    print("==================================================")
    print("Jawaban Benar:", jawaban_benar)
    print("Jawaban Salah:", jawaban_salah)
    print("Hasil Ujian:", jawaban_benar / (jawaban_benar + jawaban_salah) * 100, "%")
    print("==================================================")
    print(input("Silahkan Tekan Enter Untuk Kembali Ke Menu: "))
#----------------------------------------------------------------------------------------------------------------------------------------------

#----------------------------------------------------------------------------------------------------------------------------------------------
# BAHASA INGGRIS
#----------------------------------------------------------------------------------------------------------------------------------------------
def ambil_soal_ingris():
    soal_asli_ingris = []
    with open("soal_ingris.txt", "r") as file:
        for line in file:
            soal_asli_ingris.append(line.strip())
    return soal_asli_ingris

def buat_soal_ingris():
    soal_asli_ingris = ambil_soal_ingris()
    #acak soal yang sudah ada dlam bentuk list
    import random
    random.shuffle(soal_asli_ingris)
    
    soal_ujian_ingris = []
    for a in range(10):
        soal = soal_asli_ingris[a]
        data = soal.split("|")
        
        pertanyaan = data[0]
        semua_jawaban = data[1]
        
        jawaban = semua_jawaban.split(",")
        jawaban_benar = jawaban[0]
        random.shuffle(jawaban)
        
        #append data dictionary
        soal_ujian_ingris.append({
            "pertanyaan" : pertanyaan,
            "jawaban" : jawaban,
            "jawaban_benar" : jawaban_benar
        })
    return soal_ujian_ingris

def ujian_ingris():
    print("==================================================")
    print("              SOAL BAHASA INGGRIS                 ")
    print("==================================================")
    print()
    soal_ujian_ingris = buat_soal_ingris()
    opsi = ["A", "B", "C", "D"]
    
    #variabel untuk simpan input user
    jawaban_benar = 0
    jawaban_salah = 0
    
    for a in range(len(soal_ujian_ingris)):
        soal = soal_ujian_ingris[a]
        print("pertanyaan", a + 1, ":", soal["pertanyaan"])
        print("jawaban:")
        
        for b in range(len(soal["jawaban"])):
            jawaban = soal["jawaban"][b]
            print(opsi[b], "." ,jawaban)
            
        try:
            jawaban_user = input("Pilih Jawaban (A/B/C/D): ").upper()
            jawaban_user_index = opsi.index(jawaban_user)
            jawaban_asli_user = soal["jawaban"][jawaban_user_index]
        except:
            print("Input Tidak Sesuai!!, Silahkan Input Ulang Sesuai Format [A/B/C/D]")
            break
        else:
            if jawaban_asli_user == soal["jawaban_benar"]:
                print("Jawaban Benar")
                jawaban_benar += 1
            else:
                print("Jawaban Salah")
                jawaban_salah += 1
    print("==================================================")
    print("                    Hasil Ujian                   ")
    print("==================================================")
    print("Jawaban Benar:", jawaban_benar)
    print("Jawaban Salah:", jawaban_salah)
    print("Hasil Ujian:", jawaban_benar / (jawaban_benar + jawaban_salah) * 100, "%")
    print("==================================================")
    print(input("Silahkan Tekan Enter Untuk Kembali Ke Menu: "))
#----------------------------------------------------------------------------------------------------------------------------------------------


def menu():
    print()
while True:
    print("============================================================================================")
    print("                                     UJIAN SEKOLAH DASAR                                    ")
    print("============================================================================================")
    print()
    print("--------------------------------------------------------------------------------------------")
    print("                                          Peraturan                                         ")
    print("--------------------------------------------------------------------------------------------")
    print("A. Sebelum Melakukan Ujian Sekolah Dasar, Peserta Harap Memilih Ujian Yang Akan Dilakukan")
    print("B. Peserta Memilih Ujian Pada Menu Ujian Sekolah Dasar")
    print("C. Hasil Ujian Akan Langsung Keluar Ketika Peserta Selesai Mengerjakan Soal")
    print("D. Soal Ujian Merupakan Pilihan Ganda")
    print("E. Soal Ujian Tiap Peserta Bersifat Acak")
    print("--------------------------------------------------------------------------------------------")
    print()
    print("==========================================")
    print("           Materi Ujian Sekolah           ")
    print("==========================================")
    print("1. Matematika")
    print("2. Bahasa Indonesian")
    print("3. Kewarganegaraan")
    print("4. Bahasa Inggris")
    print("5. Keluar")
    print("==========================================")
    print(" Silahkan Pilih Menu Ujian Dari No 1 - 5  ")
    print("==========================================")
   
    try:
        pilihan = int(input("Silahkan Pilih Menu: "))
    except ValueError:
        print("Kesalahan Input, Input Hanya Angka")
        print("==================================")
        menu()
    else:
        if pilihan == 1:
            ujian()
        elif pilihan == 2:
            ujian_indo()
        elif pilihan == 3:
            ujian_pkn()
        elif pilihan == 4:
            ujian_ingris()
        elif pilihan == 5:
            pilih = input("Apakah Akan Keluar Dari Aplikasi Ujian Sekolah (y/n) ? ")
            if pilih == "y":
                exit()
            else:
                menu()
        else:
            print("Kesalahan Input, Input Terdiri No 1 - 5")
            print("=======================================")
            menu()
    menu()
    
        