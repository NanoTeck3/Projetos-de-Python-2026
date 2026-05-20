# Tamanho do quadrado
tamanho = 5

# Percorre as linhas
for i in range(tamanho):
    print(' * ' * tamanho)

# imprima um trianfulo com '*'
altura = 5

for i in range(1, altura + 1):
    print(' * ' * i)

#agora uma pirámide ou arbore
altura = 5

for i in range(1, altura + 1):
    espacos = ' ' * (altura - i)
    asteriscos = '*' * (2 * i - 1)
    print(espacos + asteriscos)


