# Condicional IF basica
idade = int(input("Qual a sua idade? "))
if idade >= 18:
    print("é maior de idade")
else:
    print("é menor idade, ainda!")

# Diferença entre ELIF e ELSE
nota = 7.5
if nota >= 9:
    print("excellente")
elif nota >= 7.5:
    print("razoável")
else:
    print("precisa melhorar")

# Varias condições do IF / ELSE
resposta = "sim"
if (resposta == "sim"):
    print("pode entrar!")
else:
    print("Voce volte para casa!")