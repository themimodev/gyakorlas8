import random

lista=[]

indul=1
megall=10

while indul<=megall:
    dobas=random.randint(1, 100)
    lista.append(dobas)
    indul+=1

print(lista)

hely=0
darab=0

while hely<=9:                 # addig fut, amíg a hely el nem éri a lista végét (9)
    if lista[hely] > 50:
        darab += 1                   # találat: a pontozó nő
    hely+=1                    # a hely minden körben lép

print(f"50-nél nagyobb számok: {darab}.")



