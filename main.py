import os
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from tkinter import filedialog
from datetime import date
from docx import Document
from num2words import num2words
import app.Validators.validations as val
from app.services.contract_service import validate_contract
from app.repositories.client_service import create_sheet, save_client, client_list, delete_client
from app.services.address_functions import get_active_addresses, build_address_placeholder
from app.ui.address_management import AddressManagerWindow
from app.services.owner_functions import get_active_owners, get_default_owner

class ValidationError(Exception):
    def __init__(self, message, widget=None):
        self.message = message
        self.widget = widget
        super().__init__(message)

class AppContrato:
    def __init__(self, root):
        self.root = root
        self.root.title("Gerador de Contrato")
        root.geometry("500x780")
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
        self.address_var = None
        self.address_combobox = None
        self.address_map = {}
        self.owner_var = None
        self.owner_combobox = None
        self.owner_map = {}

        self.create_widgets()
        self.load_address_options()
        self.load_owner_options()
    
    def read_inputs(self):
         # normalization
        self.client_name = self.name_entry.get()
        self.client_name = self.client_name.strip() #clearing leading and trailing spaces   
        self.client_name = self.client_name.split()
        self.client_name = " ".join(self.client_name)

        self.phone = self.phone_entry.get()
        self.client_cpf = self.cpf_entry.get()
        self.client_rg = self.rg_entry.get()
        self.room = self.room_entry.get()
        self.energia = self.energia_entry.get()
        self.initial_date = self.initial_date_entry.get()
        self.rent = self.rent_cents
        self.rent_due = self.rent_due_entry.get()

# Validations
    def validate_client_name(self):
        try:
            self.client_name = val.validate_client_name(self.name_entry.get())
        except ValueError as e:
            raise ValidationError(str(e), self.name_entry)

    def validate_phone(self):
        try:
            self.phone = val.validate_phone(self.phone)
        except ValueError as e:
            raise ValidationError(str(e), self.phone_entry)

    def validate_cpf(self):
        try:
            self.client_cpf = val.validate_cpf(self.client_cpf)
        except ValueError as e:
            raise ValidationError(str(e), self.cpf_entry)

    def validate_rg(self):
        try:
            self.rg = val.validate_rg(self.rg)
        except ValueError as e:
            raise ValidationError(str(e), self.rg_entry)

    def validate_room(self):
        try:
            self.room = val.validate_room(self.room)
        except ValueError as e:
            raise ValidationError(str(e), self.room_entry)

    def validate_energia(self):
        try:
            self.energia = val.validate_energia(self.energia)
        except ValueError as e:
            raise ValidationError(str(e), self.energia_entry)

    def validate_initial_date(self):
        try:
            self.initial_date = val.parse_initial_date(self.initial_date_entry.get())
        except ValueError as e:
            raise ValidationError(str(e), self.initial_date_entry)
    
    def validate_rent(self):
        try:
            self.rent_cents = val.validate_rent(self.rent_cents)
        except ValueError as e:
            raise ValidationError(str(e), self.rent_entry)

    def validate_rent_due(self):
        try:
            self.rent_due = val.validate_rent_due_day(self.rent_due)
        except ValueError as e:
            raise ValidationError(str(e), self.rent_due_entry)

    def validate_all(self):
        data ={
            "name": self.client_name,
            "phone": self.phone_entry.get(),
            "cpf": self.cpf_entry.get(),
            "rg": self.rg_entry.get(),
            "room": self.room_entry.get(),
            "energia": self.energia_entry.get(),
            "initial_date": self.initial_date,
            "rent_cents": self.rent_cents,
            "rent_due_date": self.rent_due,
        }
        self.contract_data = validate_contract(data)

# Auxiliary methods    
    def update_rent_display(self):
        value = self.rent_cents / 100
        formatted = f"{value:.2f}"
        formatted = formatted.replace(",", "X").replace(".", ",").replace("X", ".")

        self.rent_entry.delete(0, tk.END)
        self.rent_entry.insert(0, formatted)   

    def on_rent_key(self, event):
        if event.keysym == "BackSpace":
            self.rent_cents //= 10
        elif event.char.isdigit():
            self.rent_cents = self.rent_cents * 10 + int(event.char)
        else:
            return "break"
        self.update_rent_display()
        return "break"
    
    def replace_placeholder(self, paragraph, key, value, bold=False):
        for run in paragraph.runs:
            if key in run.text:
                run.text = run.text.replace(key, str(value))
                if bold:
                    run.bold = True

    def _replace_text(self, paragraph, replacements, bold_keys=None):
        bold_keys = bold_keys or set()
        for key, value in replacements.items():
            if key in paragraph.text:
                self.replace_placeholder(paragraph, key, value, bold=(key in bold_keys))

    def _replace_in_paragraphs(self, doc, replacements, bold_fields):
        for paragraph in doc.paragraphs:
            self._replace_text(paragraph, replacements, bold_fields)

    def _replace_in_tables(self, doc, replacements, bold_fields):
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    for paragraph in cell.paragraphs:
                        self._replace_text(paragraph, replacements, bold_fields)
    
    def valor_por_extenso(self):
        reais = self.rent_cents // 100
        cents = self.rent_cents % 100
        partes = []

        if reais > 0:
            texto_reais = num2words(reais, lang="pt_BR")
            partes.append(f"{texto_reais} real" if reais == 1 else f"{texto_reais} reais")
        if cents > 0:
            texto_cents = num2words(cents, lang="pt_BR")
            partes.append(f"{texto_cents} centavo" if cents == 1 else f"{texto_cents} centavos")

        return " e ".join(partes)

    def get_template_path(self) -> str:
        base_dir = os.path.dirname(__file__)
        templates_dir = os.path.join(base_dir, "Assets", "templates")
        return os.path.join(templates_dir, "Template.docx")
  
    def safe_filename(self, text: str) -> str:
        return "_".join(text.strip().split())

    def open_client_sheet(self):

        create_sheet()

        sheet_window = tk.Toplevel(self.root)
        sheet_window.title("Tabela de Inquilinos")
        sheet_window.geometry("1060x400")

        container = ttk.Frame(sheet_window, padding=10)
        container.pack(fill="both", expand=True)
        
        #Sheet
        sheet_body = ttk.Treeview(container, columns=("ID", "endereco", "nome", "cpf", "rg", "telefone", "unidade", "energia", "data_inicial", "dia_vencimento"), show="headings")
        sheet_body.grid(row=1, column=0, sticky="nsew")

        sheet_tittle = ttk.Label(
        container,
        text="Tabela de Inquilinos",
        font=("Arial", 14, "bold")
        )
        sheet_tittle.grid(row=0, column=0, sticky="w", pady=(0,10))

        sheet_body.heading("ID", text="ID")
        sheet_body.heading("endereco", text="Endereço")
        sheet_body.heading("nome", text="Nome")
        sheet_body.heading("cpf", text="CPF")
        sheet_body.heading("rg", text="RG")
        sheet_body.heading("telefone", text="Telefone")
        sheet_body.heading("unidade", text="Unidade")
        sheet_body.heading("energia", text="Energia")
        sheet_body.heading("data_inicial", text="Data Inicial")
        sheet_body.heading("dia_vencimento", text="Dia do vencimento")

        sheet_body.column("ID", width=30, anchor="center")
        sheet_body.column("endereco", width=100)
        sheet_body.column("nome", width=150)
        sheet_body.column("cpf", width=100)
        sheet_body.column("rg", width=100)
        sheet_body.column("telefone", width=100)
        sheet_body.column("unidade", width=60)
        sheet_body.column("energia", width=100)
        sheet_body.column("data_inicial", width=100)
        sheet_body.column("dia_vencimento", width=100)

        #Scroll
        scroll = ttk.Scrollbar(container, orient="vertical", command=sheet_body.yview)
        scroll.grid(row=1, column=1,sticky="ns")

        sheet_body.configure(yscroll=scroll.set)

        #Allow expansion
        container.columnconfigure(0, weight=1)
        container.rowconfigure(1, weight=1)
        
        clients = client_list()

        for client in clients:
            sheet_body.insert("", "end", values=client)
        
        self.tree = sheet_body

        #buttons (separate line)
        btn_frame = ttk.Frame(container)
        btn_frame.grid(row=2, column=0, columnspan=2, pady=10)

        ttk.Button(btn_frame, text="Abrir Contrato", command=self.open_contract_sheet).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Excluir", command=self.client_delete).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Editar", command=self.editar_cliente).pack(side="left", padx=5)

    #open contract window - new window interface
    def open_contracts(self):
        window =tk.Toplevel(self.root)
        window.title("Contratos")
        window.geometry("500x400")

        file_list = tk.Listbox(window)
        file_list.pack(fill="both", expand=True, padx=10, pady=10)

        dir_folder = os.path.dirname(__file__)
        contracts_dir = os.path.join(dir_folder, "output","contratos")

        if not os.path.isdir(contracts_dir):
            os.makedirs(contracts_dir, exist_ok=True)
            messagebox.showinfo(
                "Pasta criada!",
                "A pasta 'contratos' não existia e foi criada.\nAinda não há arquivos."
            )
        arquivos = os.listdir(contracts_dir)

        if not arquivos:
            file_list.insert(tk.END, "Nenhum arquivo encontrado.")
        else:
            for file in arquivos:
                if file.endswith(".docx"):
                    file_list.insert(tk.END, file)

        def open_file():
            selected_file = file_list.get(tk.ACTIVE)
            if selected_file == "Nenhum arquivo encontrado.":
                return
            file_path = os.path.join(contracts_dir, selected_file)
            os.startfile(file_path)

        exe_btn = ttk.Button(window, text="Abrir", command=open_file)
        exe_btn.pack(pady=10)

    #delete selected client - new window interface
    def client_delete(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Aviso", "Selecione um inquilino")
            return
        item = self.tree.item(selected)
        client_id = item["values"][0]
        confirm = messagebox.askyesno("Confirmar", "Deseja excluir registro do inquilino?")
        if confirm:
            delete_client(client_id)
            self.tree.delete(selected)

    #helpers da tabela de inquilinos
    def get_selected_client(self):
        selected = self.tree.selection()

        if not selected:
            return None
        
        item = self.tree.item(selected)
        return item["values"]
    
    def open_contract_sheet(self):
        client = self.get_selected_client()

        if not client:
            messagebox.showwarning("Aviso", "Selecione um inquilino")
            return
        
        file = client[10]

        if not file:
            messagebox.showwarning("Aviso", "Cliente não possui contrato")
            return
        
        path = os.path.join("output", "contratos", file)

        if os.path.exists(path):
            os.startfile(path)
        else:
            messagebox.showerror("Erro", "Arquivo não encontrado")

    def load_address_options(self):
        active_address = get_active_addresses()

        self.address_map = {
            address["nome_exibicao"]: address
            for address in active_address
        }

        names = list(self.address_map.keys())
        self.address_combobox["values"] = names

        if names:
            self.address_combobox.current(0)
        else:
            self.address_var.set("")

    def open_address_manager(self):
        AddressManagerWindow(self.root, self.load_address_options)

    def load_owner_options(self):
        active_owners = get_active_owners()

        self.owner_map = {
            owner["nome"]: owner
            for owner in active_owners
        }

        owner_names = list(self.owner_map.keys())
        self.owner_combobox["values"] = owner_names

        default_owner = get_default_owner()

        if default_owner and default_owner["nome"] in self.owner_map:
            self.owner_var.set(default_owner["nome"])
        elif owner_names:
            self.owner_combobox.current(0)
        else:
            self.owner_var.set("")

    def create_widgets(self):
        #ACTIONS FRAME
        self.actions_frame = ttk.Labelframe(self.root, text="Ações", padding=10)
        self.actions_frame.pack(fill="x", padx=10, pady=(10, 5))
        self.actions_frame.columnconfigure(0, weight=1)
        self.actions_frame.columnconfigure(1, weight=1)

        #Contract List Button
        self.contracts_list = ttk.Button(self.actions_frame, text="Contratos", command=self.open_contracts)
        self.contracts_list.grid(row=0, column=0, padx=5, pady=5, sticky="ew")
        #SQLite sheet button
        self.tenant_sheet = ttk.Button(self.actions_frame, text="Tabela de Inquilinos", command=self.open_client_sheet)
        self.tenant_sheet.grid(row=1, column=0, padx=5, pady=5, sticky="ew")
        #Address manager button
        self.address_manage_button = ttk.Button(self.actions_frame, text="Gerenciar endereços", command=self.open_address_manager)
        self.address_manage_button.grid(row=0, column=1, padx=5, pady=5, sticky="ew")
        
        #CONTRACT FRAME
        self.contract_frame = ttk.Labelframe(self.root, text="Dados do Contrato", padding=10)
        self.contract_frame.pack(fill="x", padx=10, pady=5)
        self.actions_frame.columnconfigure(0, weight=1)
        self.actions_frame.columnconfigure(1, weight=1)

        #Onwer manager button
        self.owner_label = ttk.Label(self.contract_frame, text="Locador: ")
        self.owner_label.grid(row=0, column=0, sticky="w", padx=5, pady=5)

        self.owner_var = tk.StringVar()
        self.owner_combobox = ttk.Combobox(
            self.contract_frame,
            textvariable=self.owner_var,
            state="readonly"
        )
        self.owner_combobox.grid(row=0, column=1, sticky="ew", padx=5, pady=5)

        #address type
        self.address_label = ttk.Label(self.contract_frame, text="Endereço:")
        self.address_label.grid(row=1, column=0, sticky="w", padx=5, pady=5)

        self.address_var = tk.StringVar()
        self.address_combobox = ttk.Combobox(
            self.contract_frame,
            textvariable=self.address_var,
            state="readonly",
            width=28
        )
        self.address_combobox.grid(row=1, column=1, sticky="ew", padx=5, pady=5)

        #client room
        self.room_label = ttk.Label(self.contract_frame, text="Nº da quitinete:")
        self.room_label.grid(row=2, column=0, sticky="w", padx=5, pady=5)

        self.room_entry = ttk.Entry(self.contract_frame)
        self.room_entry.grid(row=2, column=1, sticky="ew", padx=5, pady=5)
        self.room_entry.bind("<FocusIn>", self.clear_error_style)
        #client energia
        self.energia_label = ttk.Label(self.contract_frame, text="Unidade Consumidora de Energia:")
        self.energia_label.grid(row=3, column=0, sticky="w", padx=5, pady=5)

        self.energia_entry = ttk.Entry(self.contract_frame)
        self.energia_entry.grid(row=3, column=1, sticky="ew", padx=5, pady=5)
        self.energia_entry.bind("<FocusIn>", self.clear_error_style)
        #initial date
        self.initial_date_label = ttk.Label(self.contract_frame, text="Data Inicial:")
        self.initial_date_label.grid(row=4, column=0, sticky="w", padx=5, pady=5)

        self.initial_date_entry = ttk.Entry(self.contract_frame)
        self.initial_date_entry.grid(row=4, column=1, sticky="ew", padx=5, pady=5)
        self.initial_date_entry.bind("<FocusIn>", self.clear_error_style)
        #client rent
        self.rent_label = ttk.Label(self.contract_frame, text="Valor do aluguel:")
        self.rent_label.grid(row=5, column=0, sticky="w", padx=5, pady=5)

        self.rent_entry = ttk.Entry(self.contract_frame, justify="right")
        self.rent_entry.grid(row=5, column=1, sticky="ew", padx=5, pady=5)
        self.rent_entry.insert(0,"0,00")

        self.rent_entry.bind("<Key>", self.on_rent_key)
        self.rent_entry.bind("<FocusIn>", self.clear_error_style)
        #client rent due
        self.rent_due_label = ttk.Label(self.contract_frame, text="Dia do vencimento:")
        self.rent_due_label.grid(row=6, column=0, sticky="w", padx=5, pady=5)

        self.rent_due_entry = ttk.Entry(self.contract_frame)
        self.rent_due_entry.grid(row=6, column=1, sticky="ew", padx=5, pady=5)
        self.rent_due_entry.bind("<FocusIn>", self.clear_error_style)

        #TENANT FRAME
        self.tenant_frame = ttk.Labelframe(self.root, text="Dados do inquilino", padding=10)
        self.tenant_frame.pack(fill="x", padx=10, pady=5)
        self.tenant_frame.columnconfigure(0, weight=0)
        self.tenant_frame.columnconfigure(1, weight=0)

        #client name
        self.name_label = ttk.Label(self.tenant_frame, text="Nome completo:")
        self.name_label.grid(row=1, column=0, sticky="w", padx=5, pady=5)

        self.name_entry = ttk.Entry(self.tenant_frame, width=46)
        self.name_entry.grid(row=1, column=1, sticky="ew", padx=5, pady=5)
        self.name_entry.bind("<FocusIn>", self.clear_error_style)

        #client phone
        self.phone_label = ttk.Label(self.tenant_frame, text="Telefone:")
        self.phone_label.grid(row=2, column=0, sticky="w", padx=5, pady=5)

        self.phone_entry = ttk.Entry(self.tenant_frame)
        self.phone_entry.grid(row=2, column=1, sticky="ew", padx=5, pady=5)
        self.phone_entry.bind("<FocusIn>", self.clear_error_style)

        #client cpf
        self.cpf_label = ttk.Label(self.tenant_frame, text="CPF:")
        self.cpf_label.grid(row=3, column=0, sticky="w", padx=5, pady=5)

        self.cpf_entry = ttk.Entry(self.tenant_frame)
        self.cpf_entry.grid(row=3, column=1, sticky="ew", padx=5, pady=5)
        self.cpf_entry.bind("<FocusIn>", self.clear_error_style)

        #client rg
        self.rg_label = ttk.Label(self.tenant_frame, text="RG:")
        self.rg_label.grid(row=4, column=0, sticky="w", padx=5, pady=5)

        self.rg_entry = ttk.Entry(self.tenant_frame)
        self.rg_entry.grid(row=4, column=1, sticky="ew", padx=5, pady=5)
        self.rg_entry.bind("<FocusIn>", self.clear_error_style)

        #FOOTER FRAME
        self.footer_frame = ttk.Frame(self.root, padding=10)
        self.footer_frame.pack(fill="x", padx=10, pady=(5, 10))
        #generate pdf button
        self.generate_button = ttk.Button(
            self.footer_frame,
            text="Gerar contrato",
            command=self.on_generate_click
        )
        self.generate_button.pack(fill="x", pady=(10, 0))


    def show_errors(self, title, message, widget=None):
        messagebox.showerror(title, message)

        if widget:
            widget.config(bg="#ffdddd")
            widget.focus_set()

    def clear_error_style(self, event):
        event.widget.config(bg="white")

# Formating methods
    def format_cpf(self, cpf: str) -> str:
        cpf = "".join(filter(str.isdigit, cpf))
        return f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}"

    def format_energia(self, energia: str) -> str:
        energia = "".join(filter(str.isdigit, energia))
        return f"{energia[:1]}/{energia[1:8]}-{energia[8:]}"

# Final file generation methods
    def on_generate_click(self):
        self.read_inputs()
        
        try:
            self.validate_all()
            self.initial_date = self.contract_data["initial_date"]
            self.rent_cents = self.contract_data["rent_cents"]
            self.generate_contract()
        except ValidationError as e:
            self.show_errors("Erro ao gerar contrato", e.message, e.widget)
            return
        except ValueError as e:
            self.show_errors("Erro ao gerar contrato", str(e))
            return

        messagebox.showinfo(
            "Contrato gerado",
            "Contrato gerado com sucesso!"
        )

    def generate_contract(self):
        base_dir = os.path.dirname(__file__)
        contracts_dir = os.path.join(base_dir, "output", "contratos")
        os.makedirs(contracts_dir, exist_ok=True)

        selected_address_name = self.address_var.get().strip()
        if not selected_address_name:
            raise ValueError("Nenhum endereço selecionado.")
        
        selected_address = self.address_map.get(selected_address_name)
        if not selected_address:
            raise ValueError("Endereço selecionado inválido.")
        
        selected_owner_name = self.owner_var.get().strip()
        if not selected_owner_name:
            raise ValueError("Nenhum locador selecionado.")
        selected_owner = self.owner_map.get(selected_owner_name)
        if not selected_owner:
            raise ValueError("Locador selecinado inválido.")

        doc = Document(self.get_template_path())
        formatted_value = f"{self.rent_cents / 100:.2f}"
        formatted_value = formatted_value.replace(".", ",")
        formatted_cpf = self.format_cpf(self.client_cpf)
        formatted_energia = self.format_energia(self.energia)
        formatted_address = build_address_placeholder(selected_address)
        cidade = selected_address["cidade"]
        estado = selected_address["estado"]
        owner_name = selected_owner["nome"]
        owner_nationality = selected_owner["nacionalidade"]
        owner_marital_status = selected_owner["estado_civil"]
        owner_rg = selected_owner["rg"]
        owner_cpf = self.format_cpf(selected_owner["cpf"])
        owner_pix = selected_owner["pix"]

        replacements = {
            "{{NOME_PROPRIETARIO}}": owner_name,
            "{{NACIONALIDADE}}": owner_nationality,
            "{{ESTADO_CIVIL}}": owner_marital_status,
            "{{RG_PROPRIETARIO}}": owner_rg,
            "{{CPF_PROPRIETARIO}}": owner_cpf,
            "{{PIX}}": owner_pix,
            "{{NOME_COMPLETO}}": self.client_name.title(),
            "{{CPF}}": formatted_cpf,
            "{{RG}}": self.client_rg,
            "{{UNIDADE}}": self.room,
            "{{ENERGIA}}": formatted_energia,
            "{{DATA_INICIAL}}": self.initial_date.strftime("%d/%m/%Y"),
            "{{VALOR}}": formatted_value,
            "{{VALOR_EXTENSO}}": self.valor_por_extenso(),
            "{{DIA_VENCIMENTO}}": str(self.rent_due),
            "{{DATA_ATUAL}}": date.today().strftime("%d/%m/%Y"),
            "{{ENDERECO}}": formatted_address,
            "{{CIDADE}}": cidade,
            "{{ESTADO}}": estado,
        }

        bold_fields = {
            "{{NOME_PROPRIETARIO}}",
            "{{NOME_COMPLETO}}",
            "{{RG}}",
            "{{CPF}}",
            "{{UNIDADE}}",
            "{{ENERGIA}}",
            "{{DATA_INICIAL}}",
            "{{VALOR}}",
            "{{VALOR_EXTENSO}}",
            "{{DIA_VENCIMENTO}}",
        }

        self._replace_in_paragraphs(doc, replacements, bold_fields)
        self._replace_in_tables(doc, replacements, bold_fields)
        
        safe_name = self.safe_filename(self.client_name)
        safe_address_name = self.safe_filename(selected_address["nome_exibicao"])
        filename = f"{safe_address_name}_{safe_name}.docx"
        output_path = os.path.join(contracts_dir, filename)
        doc.save(output_path)

        create_sheet()

        save_client({
            "endereco": selected_address["nome_exibicao"],
            "nome": self.client_name.title(),
            "cpf": formatted_cpf,
            "rg": self.client_rg,
            "telefone": self.phone,
            "unidade": self.room,
            "energia": formatted_energia,
            "dia_vencimento": str(self.rent_due),
            "data_inicial": self.initial_date.strftime("%d/%m/%Y")
        })
        

    def generate_pdf(self):
        print("O PDF vai ser gerado aqui futuramente.")


if __name__ == "__main__":
    root = tk.Tk()
    app = AppContrato(root)
    root.mainloop()


    

    

