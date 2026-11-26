pontszam=int(input("Kérem a pontszámod: "))

if pontszam>=101 or pontszam<0:
    print("Nem jó pontszámot adtál meg!")
elif pontszam>=90:
    print("A jegyed: 5.")
elif pontszam>=80:
    print("A jegyed: 4.")
elif pontszam>=70:
    print("A jegyed: 3.")
elif pontszam>=55:
    print("A jegyed: 2.")
else:
    print("A jegyed: 1.")