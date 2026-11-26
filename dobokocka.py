import random

lista=[]

indulo=1
kor=8

while indulo<=kor:
    dobas = random.randint(50, 5000)
    lista.append(dobas)
    indulo+=1

print(lista)
