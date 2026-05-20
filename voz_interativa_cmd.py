import os
import platform
import time
from gtts import gTTS

class AssistenteVoz:
    def __init__(self):
        self.idioma = "pt-br"
        self.velocidade = False
        self.contador = 0
        self.executando = True
        
        # Mensagem de boas-vindas
        self.falar("Olá! Sou seu assistente de voz. Digite 'ajuda' para ver os comandos disponíveis.")
    
    def falar(self, texto):
        """Converte texto em fala e reproduz."""
        try:
            # Incrementar contador para evitar conflitos de nome de arquivo
            self.contador += 1
            
            # Gerar nome de arquivo único
            nome_arquivo = f"audio_temp_{self.contador}.mp3"
            caminho_audio = os.path.join(os.path.dirname(os.path.abspath(__file__)), nome_arquivo)
            
            print(f"\nFalando: {texto}")
            
            # Criar o arquivo de áudio
            tts = gTTS(text=texto, lang=self.idioma, slow=self.velocidade)
            tts.save(caminho_audio)
            
            # Reproduzir o áudio
            self._reproduzir_audio(caminho_audio)
            
            # Aguardar um pouco antes de excluir o arquivo
            time.sleep(1)
            
            # Tentar excluir o arquivo após a reprodução
            try:
                os.remove(caminho_audio)
            except:
                pass
                
        except Exception as e:
            print(f"Erro ao falar: {str(e)}")
    
    def _reproduzir_audio(self, caminho_arquivo):
        """Reproduz o arquivo de áudio."""
        sistema = platform.system()
        
        if sistema == 'Windows':
            os.system(f'start "" "{caminho_arquivo}"')
        elif sistema == 'Darwin':  # macOS
            os.system(f'afplay "{caminho_arquivo}"')
        else:  # Linux e outros
            os.system(f'xdg-open "{caminho_arquivo}"')
    
    def processar_comando(self, comando):
        """Processa os comandos do usuário."""
        comando = comando.lower().strip()
        
        if comando == "sair" or comando == "tchau":
            self.falar("Até logo! Foi um prazer conversar com você.")
            self.executando = False
            
        elif comando == "ajuda":
            self.mostrar_ajuda()
            
        elif comando.startswith("diga "):
            texto = comando[5:]  # Remove "diga " do início
            self.falar(texto)
            
        elif comando == "idioma português" or comando == "português":
            self.idioma = "pt-br"
            self.falar("Idioma alterado para português.")
            
        elif comando == "idioma inglês" or comando == "inglês":
            self.idioma = "en"
            self.falar("Language changed to English.")
            
        elif comando == "idioma espanhol" or comando == "espanhol":
            self.idioma = "es"
            self.falar("Idioma cambiado a español.")
            
        elif comando == "idioma francês" or comando == "francês":
            self.idioma = "fr"
            self.falar("Langue changée en français.")
            
        elif comando == "falar devagar":
            self.velocidade = True
            self.falar("Agora estou falando mais devagar.")
            
        elif comando == "falar normal":
            self.velocidade = False
            self.falar("Voltei a falar na velocidade normal.")
            
        elif comando == "qual idioma":
            idiomas = {
                "pt-br": "português",
                "en": "inglês",
                "es": "espanhol",
                "fr": "francês"
            }
            self.falar(f"O idioma atual é {idiomas.get(self.idioma, self.idioma)}.")
            
        else:
            self.falar("Desculpe, não entendi esse comando. Digite 'ajuda' para ver os comandos disponíveis.")
    
    def mostrar_ajuda(self):
        """Mostra a lista de comandos disponíveis."""
        ajuda = """
        Comandos disponíveis:
        - diga [texto]: Faz o assistente falar o texto especificado
        - idioma português/inglês/espanhol/francês: Muda o idioma
        - falar devagar: Ativa o modo de fala lenta
        - falar normal: Volta para a velocidade normal
        - qual idioma: Informa o idioma atual
        - ajuda: Mostra esta lista de comandos
        - sair ou tchau: Encerra o assistente
        """
        print(ajuda)
        self.falar("Mostrei a lista de comandos disponíveis no terminal.")

def main():
    print("=" * 50)
    print("ASSISTENTE DE VOZ INTERATIVO")
    print("=" * 50)
    print("Iniciando o assistente de voz...")
    
    assistente = AssistenteVoz()
    
    while assistente.executando:
        try:
            comando = input("\n> ")
            assistente.processar_comando(comando)
        except KeyboardInterrupt:
            print("\nEncerrando o assistente...")
            break
        except Exception as e:
            print(f"Erro: {str(e)}")
    
    print("Assistente encerrado.")

if __name__ == "__main__":
    main()