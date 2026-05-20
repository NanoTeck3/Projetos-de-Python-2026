# LEIA A IDEADE E O TEMPO DE SERVICO
# se aposentar em caso de:
# >= 65 anos ter trabalhado pelo menos 30 anos ou ter 60 anos e trablahdo 25 anos
idade = int(input("digite idade: "))
tempo_servico = int(input("digite o tempo de servo em anos: "))

if idade >- 65 or tempo_servico >= 30 or (idade >= 60 and tempo_servico >= 25):
    print("o trabalhador pode aposentar")
else:
    print("o trabalhador NAO pode aposentar")

