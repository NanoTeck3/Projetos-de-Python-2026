num1 = float(input("Ingresse o primeiro numero: "))
num2 = float(input("Ingresse o segundo numero: "))
def soma():
    rpta = num1 + num2
    print(f"{num1} + {num2} = {rpta}")

def multiplicar():
    rpta = num1 * num2
    print(f"{num1} * {num2} = {rpta}")

def dividir():
    rpta = num1 / num2
    print(f"{num1} / {num2} = {rpta}")

"""def resultado(rpta):
    match rpta:
        case 1:
            return soma()
        case 2:
            return multiplicar()
        case 3:
            return dividir()
        case _:
            return "alguma coisa errada!"
"""
# as opções são:
print("\n soma - Opcao 01")
print("multiplicacao - Opcao 02")
print("divisão - Opcao 03")
opcao = input("Informe uma opcao: ")

if opcao == "1":
    soma()
elif opcao == "2":
    multiplicar()
elif opcao == "3":
    dividir()
    breakpoint()
else:
    print("Opcao invalida!")

"""
def calc_rect_area(length, width):
    area = length * width
    print(f"{length}m. x {width}m. = {area} m2 de área")
calc_rect_area(14,10)
"""

# try to use this video for understand about Function
#https://www.youtube.com/watch?v=KW6qncswzHw
def area_square():
    length = float(input("Enter one side: "))
    width = float(input("Enter two sides: "))
    area = length * width
    print(f" Area about: {length:.3f}m.x{width:.3f}m. = {area:.3f}m2")
area_square()