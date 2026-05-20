# CASE:  exemplos
""" COMENTARIO COM 03 ASPAS
dia = str(input("Digite um dia da semana: "))
match dia:
    case "segunda" | "terça" | "quarta" | "quinta" | "sexta":
        print("dia de trabalho")
    case "sabado" | "domingo":
        print("dia de descanso")
    case _:
        print("dia inserido invalido")
"""

# PLANO CARTESIANO (x,y) ubicação no eixo
ponto_x = float(input("Digite a abcisa: "))
ponto_y = float(input("Digite a ordenada: "))
#print(f"O par ordenado é: ({ponto_x};{ponto_y})")
coordenada = (ponto_x, ponto_y)
#print(coordenada)

if ponto_x > 0 and ponto_y > 0:
    print(f"Este par ordenado, {ponto_x, ponto_y} está no IQ...")
elif ponto_x < 0 and ponto_y > 0:
    print(f"Este par ordenado, {ponto_x, ponto_y} está no IIQ...")
elif ponto_x < 0 and ponto_y < 0:
    print(f"Este par ordenado, {ponto_x, ponto_y} está no IIIQ...")
elif ponto_x > 0 and ponto_y < 0:
    print(f"Este par ordenado, {ponto_x, ponto_y} está no IVQ...")
elif ponto_x == 0 and ponto_y == 0:
    print("é no Centro (0,0)")
