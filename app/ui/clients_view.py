import tkinter as tk
from tkinter import ttk
from app.repositories.client_service import client_list, create_sheet

class ClientsView:
    def __init__(self, root):
        self.window = tk.Toplevel(root)
        self.window.title("Tabela de Inquilinos")
        self.window.geometry("1060x400")

        create_sheet()

    btn_frame = ttk.Frame(self.window)
    btn_frame.pack(pady=10)

    ttk.Button(btn_frame, text="Abrir Contrato", command=self.abrir_contrato).pack(side="left", padx=5)
    ttk.Button(btn_frame, text="Editar", command=self.editar_cliente).pack(side="left", padx=5)
    ttk.Button(btn_frame, text="Excluir", command=self.excluir_cliente).pack(side="left", padx=5)