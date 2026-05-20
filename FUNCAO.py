def saudacao():
    print("Ola Manuel ...!")
# chamar a função nomeada
saudacao()

def soma(a, b):
    return a + b
# chamar a função soma
resultado = soma(2, 3)
print("O resultado é... ", resultado)

def calcular_media(lista_numeros):
    total = sum(lista_numeros)  # usamos funcao sum
    quantidade = len(lista_numeros) #retorna numero itens objeto
    media = total / quantidade
    return media
#ingresamos os números e chamamos à def funcap calcular_media
numeros = [2,4,6,8,10] # ingresamos a lista de numeros
resultado = calcular_media(numeros) #assinamosà variavel resultado
print("a média é ... ",resultado)



