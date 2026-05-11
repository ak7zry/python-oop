#================================================
#                     ENCAPSULATION
#================================================

class Akunbank:
    __no = ""
    __saldo = 0
    
    
    def __init__(self,no):
        self.__no = no
    
    @property   
    def get_saldo(self):
        return self.__saldo
    
    @property
    def no(self):
        return self.__no
    
    def topup(self, amount):
        self.__saldo += amount
        
    def cashout(self, amount):
        if amount > self.__saldo:
            raise ValueError("Saldo Tidak Cukup")
        self.__saldo -= amount 
    
eko_akun = Akunbank("eko")
eko_akun.topup(1000000)
print("================================")
print("          ENCAPSULATION         ")    
print("================================")
print(f"Rekening {eko_akun.no}: ")
print(f"Saldo Awal {eko_akun.get_saldo}")
eko_akun.cashout(50000)
print(f"Sisa Saldo {eko_akun.get_saldo}")    
print("================================")