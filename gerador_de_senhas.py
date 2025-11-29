import random
import string
import tkinter as tk
from tkinter import ttk, messagebox


#_______ Lógica do Verificador e Gerador _____________

def verifica_forca(senha):
    """
    Critérios da força da senha:
    - Tamanho
    - Inclusão de tipos de caracteres(minúscula, maiuscula, números e símbolos)
    """
    #pONTUAÇÃO PELO COMPRIMENTO
    pontuacao = 0
    comprimento = len(senha)
    
    if comprimento >= 12:
        pontuacao+=3
    elif comprimento>=8:
        pontuacao+=2
    
    # PONTUAÇÃO PELA INCLUSÃO DE TIPOS DE CARACTERES
    if any(c.islower() for c in senha):
        pontuacao += 1
    if any(c.isupper() for c in senha):
        pontuacao += 1
    if any(c.isdigit() for c in senha):
        pontuacao += 1
    if any(c in string.punctuation for c in senha):
        pontuacao += 1
    
    # CLASSIFICAÇÃO DA FORÇA
    if pontuacao >= 6:
        return "FORTE!!"
    
    elif pontuacao >= 4:
        return "MÉDIA!!"
    
    else:
        return "FRACA!!"

def gerar_senha(tamanho, usar_min, usar_maiusc, usar_num, usar_simb):
    
    """
    Gera uma senha aleatoria com o tamanho e os tipos de caracteres especificados
    """
    caracteres_obrigatorios = []
    pool_de_caracteres = ""
    
    if usar_min:
        pool_de_caracteres += string.ascii_lowercase
        caracteres_obrigatorios.append(random.choice(string.ascii_lowercase))
    if usar_maiusc:
        pool_de_caracteres += string.ascii_uppercase
        caracteres_obrigatorios.append(random.choice(string.ascii_uppercase))
        
    if usar_num:
        pool_de_caracteres += string.digits
        caracteres_obrigatorios.append(random.choice(string.digits))
        
    if usar_simb:
        pool_de_caracteres += string.punctuation
        caracteres_obrigatorios.append(random.choice(string.punctuation))
        
    
    if tamanho < len(caracteres_obrigatorios):
        print("\n Erro: o tamanho da senha é menor que o número de tipos de caracteres selecionados. Aumente o tamanho para o mínimo necessário.") 
        tamanho = len(caracteres_obrigatorios)
        
    if not pool_de_caracteres:
        return "Não foi selecionado nenhum tipo de caractere. A senha não foi gerada."
    
    caracteres_restantes = [random.choice(pool_de_caracteres)
                            for _ in range(tamanho - len(caracteres_obrigatorios))]
    
    senha_final_lista = caracteres_obrigatorios + caracteres_restantes
    
    random.shuffle(senha_final_lista)
    
    return "".join(senha_final_lista)

#--------------Classe da Interface Gráfica---------------------
class GeradorGUI:
    def __init__(self, master):
        self.master = master
        master.title("Gerador de senhas seguras")
        master.geometry("800x800") 
        
        #Variáveis de Controle
        self.tamanho_var = tk.IntVar(value=12)
        self.minusculas_var = tk.IntVar(value=1)
        self.maiusculas_var = tk.IntVar(value=1)
        self.numeros_var = tk.IntVar(value=1)
        self.simbolos_var = tk.IntVar(value=0)
        self.senha_var = tk.StringVar()
        self.force_var = tk.StringVar(value="Aguardando Senha")
        
        self.criar_widgets()
    
    def criar_widgets(self):
        
        #Frame para organizar o Layout
        main_frame = ttk.Frame(self.master, padding="10")
        main_frame.pack(fill='both', expand=True)
        
        #Titulo
        ttk.Label(main_frame, text="Configurações de senha",
                  font=("Helvetica", 14,"bold")).grid(row=1, column=0, columnspan=2, pady=10)
        
        #Quantidade de Caracteres
        ttk.Label(main_frame, text="Tamanho da Senha:").grid(row=1, column=0, sticky='w', pady=5)
        ttk.Spinbox(main_frame, from_=6, to=30, textvariable=self.tamanho_var,
                    width=5).grid(row=1, column=1, sticky='w')
        
        #Opções de Caracteres
        ttk.Checkbutton(main_frame, text="Incluir Maiúsculas (A-Z)",
                        variable=self.maiusculas_var).grid(row=2, column=0, columnspan=2, sticky='w', pady=2)
        ttk.Checkbutton(main_frame, text="Incluir Minusculas (a-z)",
                        variable=self.minusculas_var).grid(row=3, column=0, columnspan=2, sticky='w', pady=2)
        ttk.Checkbutton(main_frame, text="Incluir Números (0-9)",
                        variable=self.numeros_var).grid(row=4, column=0, columnspan=2, sticky='w', pady=2)
        ttk.Checkbutton(main_frame, text="Incluir Simbolos (!@#$)",
                        variable=self.simbolos_var).grid(row=5, column=0, columnspan=2, sticky='w', pady=2)
        
        #Botão de Geração de Senha
        ttk.Button(main_frame, text="GERAR SENHA",
                   command=self.acao_gerar_senha).grid(row=6, column=0, columnspan=2, pady=20)
        
        #Separador Visual
        ttk.Separator(main_frame, orient='horizontal').grid(row=7, column=0, columnspan=2, pady=10)
        
        #Saída Da Senha
        ttk.Label(main_frame, text="Senha Gerada:").grid(row=8, column=0, sticky='w')
        self.senha_entry = ttk.Entry(main_frame, textvariable=self.senha_var, width=30, state='readonly')
        self.senha_entry.grid(row=9, column=0, columnspan=2, sticky='ew')
        
        #Força da Senha: Forte, Média, Fraca.
        ttk.Label(main_frame, text="Força:").grid(row=10, column=0, sticky='w', pady=5)
        self.forca_label = ttk.Label(main_frame, textvariable=self.force_var, font=("Helvetica", 12, "bold"))
        self.forca_label.grid(row=10, column=1, sticky='w', pady=5)
        
        main_frame.columnconfigure(1, weight=1)
    
    def acao_gerar_senha(self):
        
        try:
            #Obter os valores 
            tamanho = self.tamanho_var.get()
            min_s = self.minusculas_var.get()==1
            mai_s = self.maiusculas_var.get()==1
            num_s = self.numeros_var.get()==1
            sim_s = self.simbolos_var.get()==1
            
            #Chamando a função para gerar uma senha
            nova_senha = gerar_senha(tamanho, min_s,mai_s,num_s,sim_s)
            
            #Verifica e exibe uma força
            self.senha_var.set(nova_senha)
            forca = verifica_forca(nova_senha)
            self.force_var.set(forca)
            
        except ValueError as e:
            messagebox.showerror("Error de Configuração", str(e))
        except Exception as e:
            messagebox.showerror("Erro", f"Ocorreu um erro inesperado:{e}")
        
        

# --- Execução Principal do Script ---
if __name__ == "__main__":
    
    #Instancia da biblioteca para chamar a janela
    root = tk.Tk()
    
    #Estilização
    style = ttk.Style(root)
    style.theme_use('clam')
    style.configure('Minha.TButton', foreground='white', background='#4CAF50')
    
    #Instancia da classe de gerador de interface
    app = GeradorGUI(root)
    
    # Inicia o Loop principal da Janela
    root.mainloop()