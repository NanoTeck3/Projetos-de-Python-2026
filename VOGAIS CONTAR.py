# Programa: Contar o número de cada vogal em uma string em Python

lens = str(input("Digite uma palavra: "))
vogal = []
consoante = []
números = []
space = []

 # a lista produzida
vogais = 'aeiouAEIOU'
consoantes = 'bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ'
numeros = '0123456789'

# contagem de vogais na string
for i in lens:
    if i in vogais:
        vogal.append(1)
    elif i in consoantes:
        consoante.append(1)
    elif i in numeros:
        numeros.append(1)
    elif i == ' ':
        space.append(1)
# CONTAGEM DE LETRAS  com lem
    print(f'Esse Texto tem {len(vogal)} Vogais')
    print(f'Esse Texto tem {len(consoante)} Consoantes')
    print(f'Esse Texto tem {len(numeros)} Vogais')
    print(f'Esse Texto tem {len(space)} Espaços')
