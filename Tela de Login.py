import tkinter as tk
from tkinter import messagebox

def enviar():
    nome_usuario = entry_nome.get()
    email = entry_email.get()
    senha = entry_senha.get()

    if not nome_usuario or not email or not senha:
        messagebox.showwarning("Campos Incompletos", "Por favor, preencha todos os campos!")
        return
    
    print(f"Nome de Usuário: {nome_usuario}")
    print(f"E-mail: {email}")
    print(f"Senha: {senha}")
    messagebox.showinfo("Cadastro Concluído", "Cadastro realizado com sucesso!")

root = tk.Tk()
root.title("Cadastro de Usuário")

root.resizable(False, False)  

root.config(bg="#f4f4f9")

font_label = ("Arial", 12, "bold")
font_entry = ("Arial", 12)
font_button = ("Arial", 12, "bold")

label_nome = tk.Label(root, text="Nome de Usuário:", font=font_label, bg="#f4f4f9", anchor="w")
label_nome.pack(pady=(20, 5), padx=20, fill='x')
entry_nome = tk.Entry(root, width=30, font=font_entry, bd=2, relief="solid", highlightbackground="#ccc", highlightcolor="#6fa3ef")
entry_nome.pack(pady=5, padx=20)

label_email = tk.Label(root, text="E-mail:", font=font_label, bg="#f4f4f9", anchor="w")
label_email.pack(pady=5, padx=20, fill='x')
entry_email = tk.Entry(root, width=30, font=font_entry, bd=2, relief="solid", highlightbackground="#ccc", highlightcolor="#6fa3ef")
entry_email.pack(pady=5, padx=20)

label_senha = tk.Label(root, text="Senha:", font=font_label, bg="#f4f4f9", anchor="w")
label_senha.pack(pady=5, padx=20, fill='x')
entry_senha = tk.Entry(root, width=30, font=font_entry, bd=2, relief="solid", highlightbackground="#ccc", highlightcolor="#6fa3ef", show="*")
entry_senha.pack(pady=5, padx=20)

submit_button = tk.Button(root, text="Enviar", font=font_button, bg="#6fa3ef", fg="white", bd=0, width=20, height=2, command=enviar)
submit_button.pack(pady=20)

root.mainloop()
