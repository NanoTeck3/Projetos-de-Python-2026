import tkinter as tk
from tkinter import messagebox
import math
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class TrianguloPitagorasApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Triângulo de Pitágoras")
        self.root.geometry("700x600")
        self.root.configure(bg="#f0f0f0")
        
        # Variáveis para armazenar os valores
        self.cateto_oposto = tk.StringVar()
        self.cateto_adjacente = tk.StringVar()
        self.resultado_hipotenusa = tk.StringVar()
        
        # Título
        titulo = tk.Label(root, text="Cálculo da Hipotenusa", font=("Arial", 20, "bold"), bg="#f0f0f0")
        titulo.pack(pady=20)
        
        # Frame para entrada de dados
        frame_entrada = tk.Frame(root, bg="#f0f0f0")
        frame_entrada.pack(pady=10)
        
        # Cateto Oposto
        tk.Label(frame_entrada, text="Cateto Oposto (CO):", font=("Arial", 12), bg="#f0f0f0").grid(row=0, column=0, padx=10, pady=10, sticky="w")
        tk.Entry(frame_entrada, textvariable=self.cateto_oposto, font=("Arial", 12), width=15).grid(row=0, column=1, padx=10, pady=10)
        
        # Cateto Adjacente
        tk.Label(frame_entrada, text="Cateto Adjacente (CA):", font=("Arial", 12), bg="#f0f0f0").grid(row=1, column=0, padx=10, pady=10, sticky="w")
        tk.Entry(frame_entrada, textvariable=self.cateto_adjacente, font=("Arial", 12), width=15).grid(row=1, column=1, padx=10, pady=10)
        
        # Botão para calcular
        tk.Button(
            root, 
            text="Calcular Hipotenusa", 
            font=("Arial", 12, "bold"),
            bg="#4CAF50",
            fg="white",
            width=20,
            height=2,
            command=self.calcular_hipotenusa
        ).pack(pady=15)
        
        # Frame para resultado
        frame_resultado = tk.Frame(root, bg="#f0f0f0")
        frame_resultado.pack(pady=10)
        
        # Resultado
        tk.Label(frame_resultado, text="Hipotenusa:", font=("Arial", 14, "bold"), bg="#f0f0f0").pack()
        resultado_label = tk.Label(frame_resultado, textvariable=self.resultado_hipotenusa, 
                                  font=("Arial", 16), bg="white", width=20, height=2, 
                                  relief="sunken", fg="#FF0000")
        resultado_label.pack(pady=10)
        
        # Frame para visualização do triângulo
        self.frame_triangulo = tk.Frame(root, bg="#f0f0f0")
        self.frame_triangulo.pack(pady=10, fill=tk.BOTH, expand=True)
        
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
        
        # Inicializar a figura para o triângulo
        self.fig = Figure(figsize=(5, 4), dpi=100)
        self.plot = self.fig.add_subplot(111)
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.frame_triangulo)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        self.desenhar_triangulo(0, 0, 0)  # Inicializa com valores zero
    
    def calcular_hipotenusa(self):
        try:
            co = float(self.cateto_oposto.get())
            ca = float(self.cateto_adjacente.get())
            
            if co <= 0 or ca <= 0:
                messagebox.showerror("Erro", "Os valores dos catetos devem ser positivos!")
                return
                
            hipotenusa = math.hypot(co, ca)
            self.resultado_hipotenusa.set(f"{hipotenusa:.2f}")
            
            # Atualizar o desenho do triângulo
            self.desenhar_triangulo(co, ca, hipotenusa)
            
        except ValueError:
            messagebox.showerror("Erro", "Por favor, insira valores numéricos válidos!")
            self.limpar()
    
    def desenhar_triangulo(self, co, ca, hipotenusa):
        self.plot.clear()
        
        # Desenhar o triângulo
        if co > 0 and ca > 0:
            self.plot.plot([0, ca, 0, 0], [0, 0, co, 0], 'b-')
            
            # Adicionar texto com os valores
            self.plot.text(ca/2, -0.1*co, f"CA = {ca:.2f}", ha='center')
            self.plot.text(-0.1*ca, co/2, f"CO = {co:.2f}", va='center', rotation=90)
            self.plot.text(ca/2.5, co/2.5, f"H = {hipotenusa:.2f}", ha='center', rotation=math.degrees(math.atan(co/ca)))
            
            # Adicionar um ponto no ângulo reto
            self.plot.plot(0, 0, 'ro')
            
            # Desenhar o símbolo de ângulo reto
            size = min(co, ca) * 0.1
            self.plot.plot([0, size, size, 0], [0, 0, size, size], 'g-')
            
            # Configurar os limites do gráfico
            max_val = max(co, ca) * 1.2
            self.plot.set_xlim(-max_val*0.1, max_val)
            self.plot.set_ylim(-max_val*0.1, max_val)
        else:
            # Desenhar um exemplo de triângulo
            self.plot.text(0.5, 0.5, "Insira os valores dos catetos", ha='center')
            self.plot.set_xlim(0, 1)
            self.plot.set_ylim(0, 1)
        
        self.plot.set_aspect('equal')
        self.plot.set_title("Triângulo Retângulo")
        self.plot.grid(True)
        self.canvas.draw()
    
    def limpar(self):
        self.cateto_oposto.set("")
        self.cateto_adjacente.set("")
        self.resultado_hipotenusa.set("")
        self.desenhar_triangulo(0, 0, 0)

if __name__ == "__main__":
    root = tk.Tk()
    app = TrianguloPitagorasApp(root)
    root.mainloop()