import re
def formatar_cpf(cpf):
    # 1. Remove tudo que não for número
    cpf_limpo = re.sub(r'\D', '', cpf)

    # 2. Verifica se tem 11 dígitos
    if len(cpf_limpo) != 11:
        return "CPF Inválido"

    # 3. Formata usando f-string: ###.###.###-##
    return f"{cpf_limpo[:3]}.{cpf_limpo[3:6]}.{cpf_limpo[6:9]}-{cpf_limpo[9:]}"

# Entrada do usuário
cpf_entrada = input("Digite o CPF (apenas números ou com pontuação): ")
cpf_formatado = formatar_cpf(cpf_entrada)

print(f"CPF formatado: {cpf_formatado}")