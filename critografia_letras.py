def cifra_letras(texto, deslocamento):
    resultado = ""
    for caractere in texto:
        if caractere.isalpha():
            base = ord("A") if caractere.isupper() else ord("a")
            nova_letra = chr((ord(caractere) - base + deslocamento) % 26 + base)
            resultado += nova_letra
        else:
            resultado += caractere
    return resultado

while True:
    mensagem = input("Digite uma frase: ")
    chave = int(input("Digite uma chave(ex. 3): "))

    criptografado = cifra_letras(mensagem, chave)
    print("O texto encriptado é: ",criptografado)
    if input("deseja continuar? [s/n] ").lower() == "n":
        break
    else:
        print("Continuamos!")