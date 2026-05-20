""" # Calculo de Expresões algebraicas
a=float(input("insira o primeiro numero: "))
b=float(input("insira o segundo numero: "))
c=float(input("insira o terceiro numero: "))

def soma_tres(a, b, c):
    rpta = (a**2 + (a*b + c**0.5) + c)
    return f"{rpta:.3f}"

resultado = soma_tres(a,b,c)
print(resultado)
"""
################################
def sum_mult(a,b,c):
    soma = a+b+c
    multi = a*b*c
    return f"{soma:.2f}", f"{multi:.3f}"

s, m = sum_mult(2,0.6,5)
print(f"Soma:  {s}, Multi: {m}")

##################################
def fatorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * fatorial(n - 1)

# Teste
print(fatorial(4)) # Saída: 120