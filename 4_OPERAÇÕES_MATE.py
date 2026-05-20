# DEF calculator() o que é e faz?:
def calculator(a, b, operacao):
    if operacao == 'som':
        return a + b
    elif operacao == 'sub':
        return a - b
    elif operacao == 'mult':
        return a * b
    elif operacao == 'div':
        return a / b
    else:
        return "Invalid operation"

# WHILE, o que faz:
while True:
    # Porque FLOAT?
    a = float(input("ingrese o primeiro numero: "))
    b = float(input("ingrese o segundo numero: "))
    selecao = str(input("qual operação seleciona: (som, sub, mult, div): "))
    calculator(a, b, selecao)
    resultado = calculator(a, b, selecao)
    # O que significa:.3f -->
    print(f"O resultado é: {resultado:.3f}")

    continuar = input("Deseja continuar? (s/n): ").strip().lower()
    if continuar == "n":
        print("Programa encerrado.")
        # O que faz o BREAK?:
        break
    elif continuar != "s":
        print("Opção inválida! Digite apenas 's' ou 'n'.")
