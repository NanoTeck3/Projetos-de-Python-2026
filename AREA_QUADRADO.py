#ÁREA DE UM QUADRADO E CALCULE O DOBRO
lado = float(input("inserir o lado do quadrado... "))
area = lado ** 2
print(f"a área calculada é: {area}")
print(f"o dobro desta é: {area * 2}")

#DIA DA SEMANA UTILIZANDO "MATCH"
#dia = 1
dia = int(input("inserir o numero do dia da semana: "))
match dia:
    case 1:
        print("Domigo")
    case 2:
        print("segunda")
    case 3:
        print("terca")
    case 4:
        print("sabado")
    case _:
        print("outro dia ...")