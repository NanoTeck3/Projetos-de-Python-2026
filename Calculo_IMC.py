'''peso = float(input("ingrese seu peso em kilogramas: "))
altura = float(input("ingrese sua altura em metros: "))

def calculo_imc(peso, altura):
    print("sua IMC é : ", peso / altura ** 2, "em kg/m2")

calculo_imc(peso, altura)
'''

def calcular_media(numeros):
    total = sum(numeros)
    return total / len(numeros)

def main():
    notas = [8.5, 9.8, 4.5, 8.9, 10]
    resultado = calcular_media(notas)
    print(f"Média {resultado:.2f}")

if __name__ == '__main__':