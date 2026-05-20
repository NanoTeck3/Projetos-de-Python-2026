arquivo = open("mensaje.txt", "r")
msg = arquivo.read()
arquivo.close()
print(msg)

# Lendo por caminho absoluto no Windows (use raw string)
camino = r"D:\Projeto_Senac_2025-1\mensaje.txt"
with open(camino, 'r') as arq:
    m = arq.read()

#print("EXERCICIOS PYTHON")
#print(m)