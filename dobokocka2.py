import random

kezdoDobas=1
utolsoDobas=10

lista=[]

hatosokSzama=0
osszeg=0

while kezdoDobas<=utolsoDobas:
    dobas=random.randint(1,6)
    osszeg += dobas
    if dobas==6:
        hatosokSzama+=1
    lista.append(dobas)
    kezdoDobas+=1


print (lista)
print(f"Hatosok száma: {hatosokSzama}")
print(f"Dobások összege: {osszeg}")
