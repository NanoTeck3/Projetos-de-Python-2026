# CALCULE A HIPOTENUSA DE UM TRIANGULO RETANGULO COM FUNÇÃO 'MATH'
import math
co = float(input("ingrese CO: "))
ca = float(input("ingrese CA: "))
hipotenusa = math.hypot(co, ca)
#print("O resultado hipotenusa é {:.2f}".format(hipotenusa))
#print("O resultado hipotenusa é {} R$ {:.2f} {}".format("\033[4;31m", hipotenusa, "\033[m"))
print(f"o resultado é: {hipotenusa}")