# MOVER UM CARRO COM DIVERSAS CONDIÇÕES COMO ESQUERDA, DIREITA, SIGA, ....
tempo = int(input("Quantos anos tem seu carro  "))
print("carro novo" if tempo <=3 else "carro velho")
print("--FIM--")

# outro exemplo de condições IF
nome = str(input("qual seu nome "))
if nome == "Gustavo":
    print("Que nome lindo de voe ")
print("Bom dia!,{}".format(nome))

# REALIZAR UM PROGRAMA QUE SAIBA SE PODE CRIAR OU NAO UM TRIÂNGULO QUALQUER.
# OBS.: Se a soma de dois lados não for maior que o terceiro lado,não é possível fechar o triângulo
# EX. 4cm, 7cm e 12cm. Então, 12 não é menor que 11 (4 + 7). Então. Não forma triàngulo

menor = int(input("ingresse o lado menor "))
medio = int(input("ingresse o lado medio "))
maior = int(input("ingresse o lado maior "))

condicao = menor + medio
if condicao > maior:
    print("forma triângulo")
else:
    print("NAO forma triângulo. puts!")

