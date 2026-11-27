indul=1
osszeg=0
megall=5

while indul<=megall:
    ar = int(input("Kérek egy árat: "))
    osszeg += ar
    indul+=1

print(f"Összesen fizetendő: {osszeg} Ft")