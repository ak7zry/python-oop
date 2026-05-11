#=================================================
#  EXCEPTION HANDLING
#=================================================

class AkunBank:
    def __init__(self, no, saldo=0):
        self.no = no
        self.saldo = saldo
        
    def transfer(self, amount):
        if amount > self.saldo:
            raise ValueError("Saldo Tidak Cukup!!")
        self.saldo -= amount
    
print("============================")
print("     EXCEPTION HANDLING     ")    
print("============================")    
        
try:
    akun_bank = AkunBank("11212", 10000)
    akun_bank.transfer(1000000)
except ValueError as e:   # e >> ambil sebagai variabel dari ValueError
    print(f"Error: {e}")

print("============================")    
#------------------------------------------
#=================================================
# CUSTOM EXCEPTION HANDLING
#=================================================

#buat subclass error 
class SaldoTidakCukup(Exception):
    def __init__(self, pesan):
        self.pesan = pesan
        
    def __str__(self):
        return self.pesan

class AkunBank:
    def __init__(self, no, saldo=0):
        self.no = no
        self.saldo = saldo
        
    def transfer(self, amount):
        if amount > self.saldo:
            raise SaldoTidakCukup("Saldo Tidak Cukup!!")  #panggil subclass error
        self.saldo -= amount
    
print("============================")
print(" CUSTOM EXCEPTION HANDLING  ")    
print("============================")    
        
try:
    akun_bank = AkunBank("11212", 10000)
    akun_bank.transfer(1000000)
except SaldoTidakCukup as e:   # e >> ambil sebagai variabel dari ValueError
    print(f"Error: {e}")

print("============================")    