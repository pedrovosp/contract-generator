import os
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from tkinter import filedialog

class MainWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Gerador de Contrato")
        root.geometry("300x600")
        self.client_name = None
        self.phone = None
        self.client_cpf = None
        self.client_rg = None
        self.room = None
        self.energia = None
        self.initial_date = None
        self.rent = None
        self.rent_cents = 0
        self.rent_due = None
        self.contract_type = tk.StringVar(value="santarosa")

        self.create_widgets()
    
    def create_widgets(self):

        #Contract List Button
        self.contracts_list = tk.Button(self.root, text="Contratos", command=self.open_contracts)
        self.contracts_list.pack(anchor= "w", padx= 0, pady= 5)

        #SQLite sheet
        self.tenant_sheet = tk.Button(self.root, text="Tabela de Inquilinos", command=self.open_client_sheet)
        self.tenant_sheet.pack(anchor="w")

        #client name
        self.name_label = tk.Label(self.root, text="Nome completo:")
        self.name_label.pack(padx=10, pady=(10,0))

        self.name_entry = tk.Entry(self.root)
        self.name_entry.pack()
        self.name_entry.bind("<FocusIn>", self.clear_error_style)

        #client phone
        self.phone_label = tk.Label(self.root, text="Telefone:")
        self.phone_label.pack()

        self.phone_entry = tk.Entry(self.root)
        self.phone_entry.pack()
        self.phone_entry.bind("<FocusIn>", self.clear_error_style)

        #client cpf
        self.cpf_label = tk.Label(self.root, text="CPF:")
        self.cpf_label.pack()

        self.cpf_entry = tk.Entry(self.root)
        self.cpf_entry.pack()
        self.cpf_entry.bind("<FocusIn>", self.clear_error_style)

        #client rg
        self.rg_label = tk.Label(self.root, text="RG:")
        self.rg_label.pack()

        self.rg_entry = tk.Entry(self.root)
        self.rg_entry.pack()
        self.rg_entry.bind("<FocusIn>", self.clear_error_style)

        #client room
        self.room_label = tk.Label(self.root, text="Nº da quitinete:")
        self.room_label.pack()

        self.room_entry = tk.Entry(self.root)
        self.room_entry.pack()
        self.room_entry.bind("<FocusIn>", self.clear_error_style)

        #client energia
        self.energia_label = tk.Label(self.root, text="Unidade Consumidora de Energia:")
        self.energia_label.pack()

        self.energia_entry = tk.Entry(self.root)
        self.energia_entry.pack()
        self.energia_entry.bind("<FocusIn>", self.clear_error_style)

        #initial date
        self.initial_date_label = tk.Label(self.root, text="Data Inicial:")
        self.initial_date_label.pack()

        self.initial_date_entry = tk.Entry(self.root)
        self.initial_date_entry.pack()
        self.initial_date_entry.bind("<FocusIn>", self.clear_error_style)

        #client rent
        self.rent_label = tk.Label(self.root, text="Valor do aluguel:")
        self.rent_label.pack()

        self.rent_entry = tk.Entry(self.root, justify="right")
        self.rent_entry.pack()
        self.rent_entry.insert(0,"0,00")

        self.rent_entry.bind("<Key>", self.on_rent_key)
        self.rent_entry.bind("<FocusIn>", self.clear_error_style)

        #client rent due
        self.rent_due_label = tk.Label(self.root, text="Dia do vencimento:")
        self.rent_due_label.pack()

        self.rent_due_entry = tk.Entry(self.root)
        self.rent_due_entry.pack()
        self.rent_due_entry.bind("<FocusIn>", self.clear_error_style)

        #contract type
        self.template_label = tk.Label(self.root, text="Tipo de contrato:")
        self.template_label.pack(pady=(10,0))

        self.template_santarosa = tk.Radiobutton(
            self.root,
            text="Santa Rosa",
            variable=self.contract_type,
            value="santarosa"
        )
        self.template_santarosa.pack(anchor="w", padx=20)

        self.template_planalto = tk.Radiobutton(
            self.root,
            text="Planalto",
            variable=self.contract_type,
            value="planalto"
        )
        self.template_planalto.pack(anchor="w", padx=20)

        #generate pdf button
        self.generate_button = tk.Button(self.root, text="Gerar contrato", command=self.on_generate_click)
        self.generate_button.pack()