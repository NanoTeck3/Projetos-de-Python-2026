binario = int(input('ingrese um numero base 2: ...'))
# decimal = int('101001', 2)
n = len(str(binario))
valor_digitado = binario

decimal = 0
i = 0

while n >= 0:
    resto = binario % 10
    decimal = decimal + (resto * (2**i))
    n = n-1
    i = i+1
    binario = binario // 10

print('o resultado em um numero (decimal) é: ... ', decimal)