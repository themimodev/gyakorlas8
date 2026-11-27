homerseklet=int(input("Hány fok van? "))

if homerseklet<0:
    print("Fagy")
elif homerseklet>=0 and homerseklet<=25:
    print("Kellemes")
else:
    print("Meleg")