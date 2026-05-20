#num=int(5**3)
#print(num)

num1 = 10
num2 = 5
soma = num1 + num2
print(soma)

string1 = "Olá"
string2 = "Manuel"
soma = string1 + " " + string2
print(soma)

num1 = 10
num2 = 5
subtracao = num1 - num2
print(subtracao)

num1 = 10
num2 = 5
multiplicacao = num1 * num2
print(multiplicacao)

num1 = 10
num2 = 5
divisao = num1 / num2
print(divisao)

num1 = 10
num2 = 3
divisao_inteira = num1 // num2
print(divisao_inteira)

for var in range(4, 6):
    print(var, end= ' ')
#for var in range(4, 6):
#    print(var)

# Exemplos com funções matemáticas
import math

# Example usage:
result = math.sqrt(25)
print("\no resutlado é: ",result)

# média das notas com listas
def calcular_media(notas):
    return sum(notas) / len(notas)
resultado = calcular_media(7, 8.56, 10)
print(f"o calculo é: {calcular_media([8, 9.5, 10]):.3f}")