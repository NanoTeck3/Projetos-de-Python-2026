#PROGRAMA CONVERTE DE UM VALOR METROS A CM E MM
metros = float(input("ingrese a medida em metros ... "))
cm = metros * 100
mm = metros * 1000
    #print(f"resultado é: {cm}", " cm")
    #print(f"resultado é: {mm}", " mm")
print("A medida de {} metros corresponde a {:.0f} cm e {:.0f} mm".format(metros,cm,mm))

# FAZER TABUADA DE UM NUMERO QUE VOCE PEDE
numero = int(input("Tabuada de qual numero quer ... "))
tabuada = [1,2,3,4,5,6,7,8,9,10]

print("-" * 15) #duplica a linha quantas vezes quiser
#OUTRA FORMA
#print("{} x {} = {}".format(numero, 1, numero * 1))
#print("{} x {} = {}".format(numero, 2, numero * 2))
#print("{} x {} = {}".format(numero, 3, numero * 3)) ...
for i in tabuada:
    resultado = numero * i

    print(f"  {numero} x {i} = {resultado}")
    #print("{} x {} = {}".format(numero,i,resultado))
print("-" * 15)

# Estima qual palavra é maior e menor de uma LISTA
palavras = ["python","maça","xy","programação"]
maior_palavra = palavras[0]
menor_palavra = palavras[0]

for palavra in palavras:
    if len(palavra) > len(maior_palavra):
        maior_palavra = palavra
    if len(palavra) < len(menor_palavra):
        menor_palavra = palavra

print("A maior palavra é; ",maior_palavra)
print("A menor oalavra é: ", menor_palavra)

# CONTAGEM DE VOTOS COM LISTA
votos = ["A", "B", "A", "C", "C", "A", "C", "C", "B", "A"]
contagem_votos = {}

for produto in votos:
    if produto in contagem_votos:
        contagem_votos[produto] += 1
    else:
        contagem_votos[produto] = 1

print(contagem_votos)

# output:
# {'A': 4, 'B': 2, 'C': 4}