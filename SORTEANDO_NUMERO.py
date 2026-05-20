# INGRESSE QUATRO NOMES E SORTEIE UM DELES MOSTRANDO NA TELA
import random
nome_1 = str(input("ingrese o primeiro nome: "))
nome_2 = str(input("ingrese o segundo nome: "))
nome_3 = str(input("ingrese o terceiro nome: "))
nome_4 = str(input("ingrese o quarto nome: "))

#lista = ["maria", "jose", "carlos", "jesus"]
lista = [nome_1, nome_2, nome_3, nome_4]
escolhido = random.choice(lista)
print("O escolhido é {}".format(escolhido))
