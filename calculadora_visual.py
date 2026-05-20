import tkinter as tk
from tkinter import messagebox

def calculator(a, b, operation):
    try:
        if operation == 'add':
            return a + b
        elif operation == 'subtract':
            return a - b
        elif operation == 'multiply':
            return a * b
        elif operation == 'divide':
            if b == 0:
                return "Erro: Divisão por zero"
            return a / b
        else:
            return "Operação inválida"
    except Exception as e:
        return f"Erro: {str(e)}"

class CalculadoraApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora")
        self.root.geometry("400x500")
        self.root.configure(bg="#f0f0f0")
        
        # Variáveis para armazenar os valores
        self.num1 = tk.StringVar()
        self.num2 = tk.StringVar()
        self.resultado = tk.StringVar()
        
        # Título
        titulo = tk.Label(root, text="Calculadora", font=("Arial", 20, "bold"), bg="#f0f0f0")
        titulo.pack(pady=20)
        
        # Frame para entrada de dados
        frame_entrada = tk.Frame(root, bg="#f0f0f0")
        frame_entrada.pack(pady=10)
        
        # Primeiro número
        tk.Label(frame_entrada, text="Primeiro número:", font=("Arial", 12), bg="#f0f0f0").grid(row=0, column=0, padx=10, pady=10, sticky="w")
        tk.Entry(frame_entrada, textvariable=self.num1, font=("Arial", 12), width=15).grid(row=0, column=1, padx=10, pady=10)
        
        # Segundo número
        tk.Label(frame_entrada, text="Segundo número:", font=("Arial", 12), bg="#f0f0f0").grid(row=1, column=0, padx=10, pady=10, sticky="w")
        tk.Entry(frame_entrada, textvariable=self.num2, font=("Arial", 12), width=15).grid(row=1, column=1, padx=10, pady=10)
        
        # Frame para botões de operação
        frame_botoes = tk.Frame(root, bg="#f0f0f0")
        frame_botoes.pack(pady=20)
        
        # Botões de operação
        operacoes = [
            ("Adição", "add", "#4CAF50"),
            ("Subtração", "subtract", "#2196F3"),
            ("Multiplicação", "multiply", "#FF9800"),
            ("Divisão", "divide", "#F44336")
        ]
        
        for i, (texto, op, cor) in enumerate(operacoes):
            btn = tk.Button(
                frame_botoes, 
                text=texto, 
                font=("Arial", 12),
                bg=cor,
                fg="white",
                width=12,
                height=2,
                command=lambda o=op: self.calcular(o)
            )
            btn.grid(row=i//2, column=i%2, padx=10, pady=10)
        
        # Frame para resultado
        frame_resultado = tk.Frame(root, bg="#f0f0f0")
        frame_resultado.pack(pady=20)
        
        # Resultado
        tk.Label(frame_resultado, text="Resultado:", font=("Arial", 14, "bold"), bg="#f0f0f0").pack()
        tk.Label(frame_resultado, textvariable=self.resultado, font=("Arial", 16), bg="white", width=20, height=2, relief="sunken").pack(pady=10)
        
        # Botão para limpar
        tk.Button(
            root, 
            text="Limpar", 
            font=("Arial", 12),
            bg="#607D8B",
            fg="white",
            width=10,
            command=self.limpar
        ).pack(pady=10)
    
    def calcular(self, operacao):
        try:
            a = float(self.num1.get())
            b = float(self.num2.get())
            
            resultado = calculator(a, b, operacao)
            
            # Formatando o resultado para exibir apenas 2 casas decimais se for float
            if isinstance(resultado, float):
                self.resultado.set(f"{resultado:.2f}")
            else:
                self.resultado.set(resultado)
                
        except ValueError:
            messagebox.showerror("Erro", "Por favor, insira números válidos!")
            self.limpar()
    
    def limpar(self):
        self.num1.set("")
        self.num2.set("")
        self.resultado.set("")

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculadoraApp(root)
    root.mainloop()