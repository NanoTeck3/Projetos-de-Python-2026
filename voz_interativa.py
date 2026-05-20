import tkinter as tk
from tkinter import ttk, messagebox
from gtts import gTTS
import os
import platform
import threading
import time

class VozInterativaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Voz Interativa")
        self.root.geometry("500x400")
        self.root.configure(bg="#f0f0f0")
        
        # Variáveis
        self.texto_para_falar = tk.StringVar(value="Olá mundo")
        self.idioma = tk.StringVar(value="pt-br")
        self.velocidade = tk.BooleanVar(value=False)
        
        # Título
        titulo = tk.Label(root, text="Voz Interativa", font=("Arial", 20, "bold"), bg="#f0f0f0")
        titulo.pack(pady=20)
        
        # Frame principal
        frame_principal = tk.Frame(root, bg="#f0f0f0")
        frame_principal.pack(pady=10, fill=tk.BOTH, expand=True)
        
        # Área de texto
        tk.Label(frame_principal, text="Digite o texto:", font=("Arial", 12), bg="#f0f0f0").pack(anchor="w", padx=20)
        
        self.texto_entry = tk.Text(frame_principal, height=5, width=50, font=("Arial", 12))
        self.texto_entry.pack(padx=20, pady=5, fill=tk.X)
        self.texto_entry.insert("1.0", "Olá mundo")
        
        # Frame de opções
        frame_opcoes = tk.Frame(frame_principal, bg="#f0f0f0")
        frame_opcoes.pack(pady=10, fill=tk.X, padx=20)
        
        # Opções de idioma
        tk.Label(frame_opcoes, text="Idioma:", font=("Arial", 12), bg="#f0f0f0").grid(row=0, column=0, sticky="w", pady=5)
        
        idiomas = [
            ("Português", "pt-br"),
            ("Inglês", "en"),
            ("Espanhol", "es"),
            ("Francês", "fr")
        ]
        
        idioma_frame = tk.Frame(frame_opcoes, bg="#f0f0f0")
        idioma_frame.grid(row=0, column=1, sticky="w", pady=5)
        
        for i, (nome, codigo) in enumerate(idiomas):
            tk.Radiobutton(
                idioma_frame, 
                text=nome, 
                value=codigo, 
                variable=self.idioma, 
                bg="#f0f0f0",
                font=("Arial", 11)
            ).grid(row=0, column=i, padx=10)
        
        # Opção de velocidade
        tk.Checkbutton(
            frame_opcoes, 
            text="Falar devagar", 
            variable=self.velocidade, 
            bg="#f0f0f0",
            font=("Arial", 11)
        ).grid(row=1, column=0, columnspan=2, sticky="w", pady=5)
        
        # Frame de botões
        frame_botoes = tk.Frame(frame_principal, bg="#f0f0f0")
        frame_botoes.pack(pady=20)
        
        # Botão para falar
        tk.Button(
            frame_botoes, 
            text="Falar", 
            font=("Arial", 12, "bold"),
            bg="#4CAF50",
            fg="white",
            width=10,
            command=self.falar_texto
        ).grid(row=0, column=0, padx=10)
        
        # Botão para limpar
        tk.Button(
            frame_botoes, 
            text="Limpar", 
            font=("Arial", 12),
            bg="#607D8B",
            fg="white",
            width=10,
            command=self.limpar
        ).grid(row=0, column=1, padx=10)
        
        # Status
        self.status_var = tk.StringVar(value="Pronto")
        self.status_label = tk.Label(root, textvariable=self.status_var, font=("Arial", 10), bg="#f0f0f0", fg="#666666")
        self.status_label.pack(side=tk.BOTTOM, pady=10)
        
        # Inicializar contador de arquivos
        self.contador_arquivos = 0
    
    def falar_texto(self):
        """Converte o texto para fala e reproduz."""
        texto = self.texto_entry.get("1.0", tk.END).strip()
        
        if not texto:
            messagebox.showwarning("Aviso", "Por favor, digite algum texto para falar.")
            return
        
        # Atualizar status
        self.status_var.set("Gerando áudio...")
        self.root.update()
        
        # Executar em uma thread separada para não congelar a interface
        threading.Thread(target=self._processar_fala, args=(texto,), daemon=True).start()
    
    def _processar_fala(self, texto):
        try:
            # Incrementar contador para evitar conflitos de nome de arquivo
            self.contador_arquivos += 1
            
            # Gerar nome de arquivo único
            nome_arquivo = f"audio_temp_{self.contador_arquivos}.mp3"
            caminho_audio = os.path.join(os.path.dirname(os.path.abspath(__file__)), nome_arquivo)
            
            # Criar o arquivo de áudio
            tts = gTTS(text=texto, lang=self.idioma.get(), slow=self.velocidade.get())
            tts.save(caminho_audio)
            
            # Atualizar status
            self.status_var.set("Reproduzindo áudio...")
            self.root.update()
            
            # Reproduzir o áudio
            self._reproduzir_audio(caminho_audio)
            
            # Aguardar um pouco antes de excluir o arquivo
            time.sleep(1)
            
            # Tentar excluir o arquivo após a reprodução
            try:
                os.remove(caminho_audio)
            except:
                pass
            
            # Atualizar status
            self.status_var.set("Pronto")
            
        except Exception as e:
            self.status_var.set(f"Erro: {str(e)}")
            messagebox.showerror("Erro", f"Ocorreu um erro: {str(e)}")
    
    def _reproduzir_audio(self, caminho_arquivo):
        """Reproduz o arquivo de áudio."""
        sistema = platform.system()
        
        if sistema == 'Windows':
            os.system(f'start "" "{caminho_arquivo}"')
        elif sistema == 'Darwin':  # macOS
            os.system(f'afplay "{caminho_arquivo}"')
        else:  # Linux e outros
            os.system(f'xdg-open "{caminho_arquivo}"')
    
    def limpar(self):
        """Limpa o campo de texto."""
        self.texto_entry.delete("1.0", tk.END)
        self.status_var.set("Pronto")

if __name__ == "__main__":
    root = tk.Tk()
    app = VozInterativaApp(root)
    root.mainloop()