import random
def jogo_adivina():
 #   print("Bem vindo ....")

    numero_secreto = random.randint(1,100)
    print(numero_secreto)
    tentativas = 0
    max_tentativas = 5

    while tentativas < max_tentativas:
        palpite = int(input("Tente adivinar um número... "))
        if palpite == numero_secreto:
            print("Parabens! achou ....")
            break
        elif palpite > numero_secreto:
            print("tente um numero menor ... ")
        else:
            print("tente um numero maior ...")
        tentativas += 1
        if tentativas == max_tentativas:
            print(f"fim do jogo!, o numero era {numero_secreto}. ")
jogo_adivina()