velocidade = int(input("Qual a velocidade do carro? "))
if velocidade > 80:
    print("foi multado")
 #   multa = ((velocidade - 80) * 5) - 80
  #  print(f"ganhou multa é: {multa}")
    print(f"Voce passou a {velocidade} km/h \nporem, a sua multa é: {((velocidade - 80) * 5) - 80} reais")
else:
    print(f"dirija com cuidado..., multa é {multa}")