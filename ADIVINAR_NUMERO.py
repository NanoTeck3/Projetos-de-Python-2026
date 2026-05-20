import random
def adivinar():
    print("benvindo")
    num_random = random.randint(1, 10)
    print(num_random)

    tentativas = 0
    max_tentativas = 3
    while tentativas < max_tentativas:
        palpite = int(input("Ingrese um numero: "))
        if palpite == num_random:
            print("ACERTOU ...")
            break

        elif palpite > num_random:
            print("bajale...")
        else:
            print("subele...")
        tentativas = tentativas + 1

    if tentativas == max_tentativas:
        print(f"Fim do jogo, o numero é: .. {num_random}")
adivinar()
