import tkinter as tk

def atualizar_lista(valor):
    valor_atual = display.get()
    display.delete(0, tk.END)
    display.insert(tk.END, valor_atual + valor)

def calcular():
    try:
        resultado = eval(display.get())
        display.delete(0, tk.END)
        display.insert(tk.END, str(resultado))
    except Exception as e:
        display.delete(0, tk.END)
        display.insert(tk.END, "Erro")

def limpar():
    display.delete(0, tk.END)

root = tk.Tk()
root.title("Calculadora")

display = tk.Entry(root, width=20, font=("Arial", 24), borderwidth=2, relief="solid", justify="right")
display.grid(row=0, column=0, columnspan=4)

buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3)
]

for (text, row, col) in buttons:
    if text == "=":
        tk.Button(root, text=text, width=5, height=2, font=("Arial", 18), command=calcular).grid(row=row, column=col)
    else:
        tk.Button(root, text=text, width=5, height=2, font=("Arial", 18), command=lambda value=text: atualizar_lista(value)).grid(row=row, column=col)

tk.Button(root, text="C", width=5, height=2, font=("Arial", 18), command=limpar).grid(row=5, column=0, columnspan=2)

root.mainloop()
