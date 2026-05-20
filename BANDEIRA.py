from colorama import Fore, Style

# Função para desenhar a bandeira do Peru com asteriscos
def desenhar_bandeira_peru():
    # Vermelho (parte superior)
    print(Fore.RED + '*' * 10, end = "")
    print(Fore.WHITE + '*' * 10, end = "")
    print(Fore.RED + '*' * 10)

    print(Fore.RED + '*' * 10, end = "")
    print(Fore.WHITE + '*' * 10, end = "")
    print(Fore.RED + '*' * 10)

    print(Fore.RED + '*' * 10, end = "")
    print(Fore.WHITE + '*' * 10, end = "")
    print(Fore.RED + '*' * 10)

    print(Fore.RED + '*' * 10, end = "")
    print(Fore.WHITE + '*' * 10, end = "")
    print(Fore.RED + '*' * 10)
    # Resetar as cores
    print(Style.RESET_ALL)
# Chamar a função para desenhar a bandeira
desenhar_bandeira_peru()