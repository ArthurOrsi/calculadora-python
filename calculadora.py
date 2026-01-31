import tkinter as tk

# ---------------- FUNÇÕES ----------------
def clicar(valor):
    visor.insert(tk.END, valor)

def limpar():
    visor.delete(0, tk.END)

def calcular():
    try:
        resultado = eval(visor.get())
        limpar()
        visor.insert(0, str(resultado))
    except:
        limpar()
        visor.insert(0, "Erro")

# ---------------- JANELA ----------------
janela = tk.Tk()
janela.title("Calculadora")
janela.geometry("300x400")
janela.resizable(False, False)

# ---------------- VISOR ----------------
visor = tk.Entry(
    janela,
    font=("Arial", 20),
    justify="right",
    bd=10
)
visor.pack(fill="x", padx=10, pady=10)

# ---------------- BOTÕES ----------------
botoes = [
    ("7", "8", "9", "/"),
    ("4", "5", "6", "*"),
    ("1", "2", "3", "-"),
    ("0", ".", "=", "+")
]

frame = tk.Frame(janela)
frame.pack(expand=True, fill="both")

for linha in botoes:
    linha_frame = tk.Frame(frame)
    linha_frame.pack(expand=True, fill="both")
    for botao in linha:
        if botao == "=":
            b = tk.Button(
                linha_frame, text=botao,
                font=("Arial", 18),
                command=calcular
            )
        else:
            b = tk.Button(
                linha_frame, text=botao,
                font=("Arial", 18),
                command=lambda x=botao: clicar(x)
            )
        b.pack(side="left", expand=True, fill="both")

# botão limpar
tk.Button(
    janela,
    text="C",
    font=("Arial", 18),
    command=limpar
).pack(fill="x")

# ---------------- EXECUÇÃO ----------------
janela.mainloop()
