# ================================================
#                  POLYMORPHISM
# ================================================

# parent class
class Hewan:
    def __init__(self, nama):
        self.nama = nama
        
    def suara(self):
        return "Suara Hewan"
    
# child class
class Anjing(Hewan):
    # override method suara di parent class
    def suara(self):
        return "Guk Guk!"
    
class Kucing(Hewan):
    # override method suara di parent class
    def suara(self):
        return "Meow!"
    
class Sapi(Hewan):
    # override method suara di parent class
    def suara(self):
        return "Mooooo!"
    
# polymorphism in action
hewan_list = [
    Anjing("Buddy"),
    Kucing("Tom"),
    Sapi("Bestie")
]

# method yang sama, behavior berbeda
print("=====================")
print("     POLYMORPHISM"    )
print("=====================")
for hewan in hewan_list:
    print(hewan.suara())
    
print("=====================")
# -----------------------------------------------------------------------
# ==============================
#   POLYMORPHISM - DUCK TYPING
# ==============================

class Mobil:
    def start(self):
        print( "Mesin Mobil Menyala")    
class Motor:
    def start(self):
        print( "Mesin Motor Menyala")    
class Perahu:
    def start(self):
        print( "Mesin Perahu Menyala")
    
# function polymorphism
print("==============================")
print("  POLYMORPHISM - DUCK TYPING ")
print("==============================")
def operasi_kendaraan(Kendaraan):
    Kendaraan.start()

    
# polymorphism dengan duck typing
kendaran_list = [
    Mobil(),
    Motor(),
    Perahu()
]

for kendaraan in kendaran_list:
    operasi_kendaraan(kendaraan)
print("==============================")
# -----------------------------------------------------------------------
# =======================================
#   POLYMORPHISM - OPERTOR OVERLOADING
# =======================================
class Apple:
    # buat constructor
    def __init__(self, jumlah):
        self.jumlah = jumlah
        
    def __add__(self, other):
        return Apple(self.jumlah + other.jumlah)
    
    def __str__(self):
        return f"Apple : {self.jumlah}"
    
apple1 = Apple(5)
apple2 = Apple(3)
apple3 = apple1 + apple2 # = apple1.__add__(apple2)
print("=======================================")
print("  POLYMORPHISM - OPERTOR OVERLOADING   ")
print("=======================================")
print(apple3)
print("=======================================")
# -----------------------------------------------------------------------
# =======================================
#   POLYMORPHISM - ABSTRACT BASE CLASS
# =======================================

from abc import ABC, abstractmethod
import math

class Shape(ABC):
    
    @abstractmethod  #menandakan method ini abstrak dan wajib di implementasikan ke semua child class
    def area(self):
        pass
    
class Rectangle(Shape):
    def __init__(self,length, width):
        self.length = length
        self.width = width
        
    def area (self):
        return self.length * self.width
    
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
        
    def area(self):
        return math.pi * self.radius ** 2
    
Shape = [
    Rectangle(5,3),
    Circle(2)
]

print("=======================================")
print("  POLYMORPHISM - ABSTRACT BASE CLASS   ")
print("=======================================")

for s in Shape:
    print(f"Area is {s.area()}")  #area -> def area dari rectangle dan circle
    
print("=======================================")