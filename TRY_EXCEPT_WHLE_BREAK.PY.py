while True:
    try:
        num1 = float(input("digite um numero: "))
        print(f"voce digitou um numero: {num1:.2f}")    # imprime o numero com 2 casas
        print(f"Outro formato é:  {num1:.4f}")          # imprime o numero com 4 casas
        print(f"Outro formato é:  {num1:.0f}")  # imprime o numero com 0 casas
        resposta = input("deseja continuar? [S/N]")
        if resposta == "n":
            break
        else:
            continue
    except ValueError:  #captura o erro e emite uma mensagem
        print("Valor invalido, só numero!")

"""
while True:
    try:
        # Solicita a entrada e converte para minúsculo
        resposta = input("Deseja continuar? [s/n]: ").lower().strip()

        # Validação simples
        if resposta == 's':
            print("Continuando...\n")
            break  # Sai do loop e continua o programa
        elif resposta == 'n':
            print("Encerrando o programa.")
            exit()  # Encerra o programa
        else:
            # Levanta um erro caso não seja 's' ou 'n'
            raise ValueError("Entrada inválida!")

    except ValueError as e:
        print(f"Erro: {e} Por favor, digite 's' ou 'n'.")
"""

# Outra forma de: Continua ou nao S/N
while True:
    # Chama a função
    #formou_triangulo()  #função a ser chamada
    print("iniciando...")
    # Pergunta se deseja continuar
    continuar = input("Deseja continuar? (s/n): ").strip().lower()

    if continuar == "n":
        print("Programa encerrado.")
        break
    elif continuar != "s":
        print("Opção inválida! Digite apenas 's' ou 'n'.")