# Trabalhando com funções para o IMC
def calculo_IMC(peso, altura):
    print(peso/altura ** 2)
calculo_IMC(75, 1.68)

print("***************************************")
# Trabalhando com fórmulas para o IMC
peso = float(input("Qual o seu peso? "))
altura = float(input("Qual a sua altura? "))
#definindo açõo da FUNCTION
def calculando_IMC(peso, altura):
    print(f"Sua IMC é: {peso/altura ** 2:.2f}","% em Kg/m2.")
calculando_IMC(peso, altura)
