import os
from gtts import gTTS
import re
import platform

def ler_arquivo(caminho_arquivo):
    """Lê o conteúdo de um arquivo."""
    with open(caminho_arquivo, 'r', encoding='utf-8') as arquivo:
        return arquivo.read()

def formatar_codigo_para_fala(codigo):
    """Converte o código em um texto mais adequado para narração."""
    # Substituir símbolos comuns por suas descrições verbais
    codigo = re.sub(r'\+', ' mais ', codigo)
    codigo = re.sub(r'-', ' menos ', codigo)
    codigo = re.sub(r'\*', ' vezes ', codigo)
    codigo = re.sub(r'/', ' dividido por ', codigo)
    codigo = re.sub(r'=', ' igual a ', codigo)
    codigo = re.sub(r'==', ' igual a igual a ', codigo)
    codigo = re.sub(r'!=', ' diferente de ', codigo)
    codigo = re.sub(r'<', ' menor que ', codigo)
    codigo = re.sub(r'>', ' maior que ', codigo)
    codigo = re.sub(r'<=', ' menor ou igual a ', codigo)
    codigo = re.sub(r'>=', ' maior ou igual a ', codigo)
    codigo = re.sub(r'#', ' comentário: ', codigo)
    codigo = re.sub(r'\(', ' abre parênteses ', codigo)
    codigo = re.sub(r'\)', ' fecha parênteses ', codigo)
    codigo = re.sub(r'\[', ' abre colchetes ', codigo)
    codigo = re.sub(r'\]', ' fecha colchetes ', codigo)
    codigo = re.sub(r'\{', ' abre chaves ', codigo)
    codigo = re.sub(r'\}', ' fecha chaves ', codigo)
    codigo = re.sub(r'\"', ' aspas ', codigo)
    codigo = re.sub(r'\'', ' aspas simples ', codigo)
    codigo = re.sub(r':', ' dois pontos ', codigo)
    codigo = re.sub(r';', ' ponto e vírgula ', codigo)
    codigo = re.sub(r',', ' vírgula ', codigo)
    codigo = re.sub(r'\.', ' ponto ', codigo)
    codigo = re.sub(r'\n', ' nova linha. ', codigo)
    codigo = re.sub(r'\t', ' tabulação ', codigo)
    
    # Adicionar descrições para palavras-chave comuns em Python
    codigo = re.sub(r'\bfor\b', ' Para ', codigo)
    codigo = re.sub(r'\bin\b', ' em ', codigo)
    codigo = re.sub(r'\brange\b', ' intervalo ', codigo)
    codigo = re.sub(r'\bif\b', ' Se ', codigo)
    codigo = re.sub(r'\belse\b', ' Senão ', codigo)
    codigo = re.sub(r'\belif\b', ' Senão se ', codigo)
    codigo = re.sub(r'\bwhile\b', ' Enquanto ', codigo)
    codigo = re.sub(r'\bdef\b', ' Definir função ', codigo)
    codigo = re.sub(r'\breturn\b', ' Retornar ', codigo)
    codigo = re.sub(r'\bclass\b', ' Classe ', codigo)
    codigo = re.sub(r'\bimport\b', ' Importar ', codigo)
    codigo = re.sub(r'\bfrom\b', ' De ', codigo)
    codigo = re.sub(r'\bTrue\b', ' Verdadeiro ', codigo)
    codigo = re.sub(r'\bFalse\b', ' Falso ', codigo)
    codigo = re.sub(r'\bNone\b', ' Nenhum ', codigo)
    codigo = re.sub(r'\bprint\b', ' Imprimir ', codigo)
    codigo = re.sub(r'\bend\b', ' fim ', codigo)
    
    # Limpar espaços extras
    codigo = re.sub(r'\s+', ' ', codigo)
    
    return codigo

def criar_audio(texto, nome_arquivo, idioma='pt-br'):
    """Cria um arquivo de áudio a partir do texto."""
    tts = gTTS(text=texto, lang=idioma, slow=False)
    tts.save(nome_arquivo)
    return nome_arquivo

def reproduzir_audio(caminho_arquivo):
    """Reproduz o arquivo de áudio."""
    sistema = platform.system()
    
    if sistema == 'Windows':
        os.system(f'start {caminho_arquivo}')
    elif sistema == 'Darwin':  # macOS
        os.system(f'afplay {caminho_arquivo}')
    else:  # Linux e outros
        os.system(f'xdg-open {caminho_arquivo}')

def main():
    # Caminho do arquivo de código
    caminho_codigo = "c:\\Users\\NanoTeck\\OneDrive\\Documents\\VS CODE- - 2025- PYTHON\\Projeto_Senac_2025-1\\test.py"
    
    # Caminho do arquivo de áudio
    caminho_audio = "c:\\Users\\NanoTeck\\OneDrive\\Documents\\VS CODE- - 2025- PYTHON\\Projeto_Senac_2025-1\\test_audio.mp3"
    
    print("Lendo o arquivo de código...")
    codigo = ler_arquivo(caminho_codigo)
    
    print("Formatando o código para narração...")
    texto_narravel = formatar_codigo_para_fala(codigo)
    
    print("Criando o arquivo de áudio (isso pode levar alguns segundos)...")
    criar_audio(texto_narravel, caminho_audio)
    
    print(f"Áudio criado com sucesso: {caminho_audio}")
    print("Reproduzindo o áudio...")
    reproduzir_audio(caminho_audio)

if __name__ == "__main__":
    main()