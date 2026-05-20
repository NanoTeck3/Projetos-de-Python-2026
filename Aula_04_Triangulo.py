def formou_triangulo():
# Ingressamos os dados dos 3 triangulos
    lado_01 = int(input("Digite o lado do 01: "))
    lado_02 = int(input("Digite o lado do 02: "))
    lado_03 = int(input("Digite o lado do 03: "))

    # Analisamos que: a soma do lado_01 + lado_02 > lado_03 para formar triângulo
    if ((lado_01+lado_02 > lado_03) and (lado_01+lado_03 > lado_02) and (lado_02+lado_03 > lado_01)):
        print("Formou triângulo")
    else:
        print("Não forma triângulo")

# Continua ou nao S/N
while True:
    # Chama a função
    formou_triangulo()
    # Pergunta se deseja continuar
    continuar = input("Deseja continuar? (s/n): ").strip().lower()

    if continuar == "n":
        print("Programa encerrado.")
        break
    elif continuar != "s":
        print("Opção inválida! Digite apenas 's' ou 'n'.")