class Kitob:
     def __init__(self, nomi,muallifi, sahifasi):
         self.nomi = nomi
         self.muallifi = muallifi
         self.sahifasi = sahifasi


kitob1 = Kitob("Sariq devni minib", "Xudoyberdi To'xtaboyev", 320)
kitob2 = Kitob("Dunyoning ishlari", "O'tkir Hoshimov", 250)


print(kitob1.nomi, " ",kitob1.muallifi," ", kitob1.sahifasi, "sahifa")
print(kitob2.nomi," ",kitob2.muallifi," ",kitob2.sahifasi, "sahifa")



class House:
    def __init__(self, manzil,xonalarsoni,narxi):
        self.manzil = manzil
        self.xonalarsoni = xonalarsoni
        self.narxi = narxi

House1 = House("termiz shahar bog'shamol mahallasi", "5 xonali", "narxi 50000$")
House2 = House("termiz shahar yulduz mahallasi", "6 xonali", "narxi 55000$")

print(House1.manzil," ",House1.xonalarsoni," ",House1.narxi)
print(House2.manzil," ",House2.xonalarsoni," ",House2.narxi)


class Resturant:
    def __init__(self, nomi,taomturi, ochilishvaqti):
        self.nomi = nomi
        self.taomturi = taomturi
        self.ochilishvaqti = ochilishvaqti

Resturant1 = Resturant("Safiya resturant", "shashlik yumshoq gusht", "ertalab soat 8:00 da")
Resturant2 = Resturant("Samarqand resturant", "tandir gushti juponcha","ertalab soat 7:00 da")

print(Resturant1.nomi," ",Resturant1.taomturi," ",Resturant1.ochilishvaqti)
print(Resturant2.nomi," ",Resturant2.taomturi," ",Resturant2.ochilishvaqti)



class Car:
    def __init__(self, markasi,madeli,yili):
        self.markasi = markasi
        self.madeli = madeli
        self.yili = yili
Car1 = Car("Chevrolet", "Malibu",2020)
Car2 = Car("BYD","chazor",2022)

print(Car1.markasi," ",Car1.madeli," ",Car1.yili)
print(Car2.markasi," ",Car2.madeli," ",Car2.yili)
