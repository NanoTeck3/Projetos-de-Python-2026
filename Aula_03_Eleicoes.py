# Inserir a quantidade de eleitores realizados
from time import process_time_ns

voto_branco = int(input("Ingrese o total votos brancos: "))
voto_valido = int(input("Ingrese o total votos validos: "))
voto_nulo = int(input("Ingrese o total votos nulos: "))

# Calculamos o total de eleitores
total_eleitor = voto_nulo + voto_valido + voto_branco

# Calculamos o percentual de cada grupo de votos
per_brancos = (voto_branco/total_eleitor) * 100
per_nulos = (voto_nulo/total_eleitor) * 100
per_validos = (voto_valido/total_eleitor) * 100

# Resultados obtido e impressos
print("Total de votos: ", total_eleitor, "pessoas votantes")
print(f"O percentual dos Validos: {per_validos:.2f}%")
print(f"O percentual dos Brancos: {per_brancos:.2f}%")
print(f"O percentual dos Nulos: {per_nulos:.2f}%")
