szam1=int(input("Kérek egy számot: "))
szam2=int(input("Kérek még egy számot: "))

print(f"Első szám: {szam1}")
print(f"Második szám: {szam2}")

print(f"Az összeg: {szam1+szam2}")

if szam1>szam2:
    print(f"A nagyobb: {szam1}")
elif szam1<szam2:
    print(f"A nagyobb: {szam2}")
else:
    print("Egyforma a két szám.")
