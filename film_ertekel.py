def ertekeles():
    filmCim = input("Kérem a film címét: ")
    megjelenEv = int(input("Megjelenés éve: "))
    ertekel = int(input("Értékelésed: "))

    if ertekel < 0:
        print("Az értékelés nem lehet negatív!")
    elif ertekel > 10:
        print("10 pont feletti értékelés nem elfogadható!")
    else:
        print("Köszönjük az értékelést!")
        print(f"Összefoglaló: {filmCim}, {megjelenEv}, {ertekel} pont")
