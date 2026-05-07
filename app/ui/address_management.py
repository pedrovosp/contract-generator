import tkinter as tk
from tkinter import ttk, messagebox
from app.services.address_functions import load_addresses, address_save, remove_address

class AddressManagerWindow:
    def __init__(self, parent, refresh_callback):
        self.parent = parent
        self.refresh_callback = refresh_callback
        self.window = tk.Toplevel(parent)
        self.window.title("Gerenciar endereços")
        self.window.geometry("700x800")

        self.addresses = []
        self.address_list = None
        self.name_entry = None
        self.street_entry = None
        self.number_entry = None
        self.neighborhood_entry = None
        self.city_entry = None
        self.state_entry = None

        self.create_widget()
        self.load_address_list()

        return
    
    def create_widget(self):
        self.window.columnconfigure(0, weight=1)
        self.window.rowconfigure(1, weight=1)

        title_label = ttk.Label(
            self.window,
            text="Gerenciamento de endereços",
            font=("Arial", 14, "bold")
        )
        title_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")

        content_frame = ttk.Frame(self.window, padding=10)
        content_frame.grid(row=1, column=0, sticky="nsew")
        content_frame.columnconfigure(0, weight=1)
        content_frame.columnconfigure(1, weight=1)
        content_frame.rowconfigure(0, weight=1)

        list_frame = ttk.Frame(content_frame)
        list_frame.grid(row=0, column=0, padx=(0,10), sticky="nsew")
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(1, weight=1)

        list_label = ttk.Label(list_frame, text="Endereços cadastrados")
        list_label.grid(row=0, column=0, sticky="w", pady=(0, 5))

        self.address_list = tk.Listbox(list_frame, height=15)
        self.address_list.grid(row=1, column=0, sticky="nsew")

        form_frame = ttk.Frame(content_frame)
        form_frame.grid(row=0, column=1, sticky="nsew")
        form_frame.columnconfigure(1, weight=1)

        #save button
        save_button = ttk.Button(
            form_frame,
            text="Salvar endereço",
            command=self.save_address
        )
        save_button.grid(row=6, column=0, columnspan=2, sticky="ew", pady=(15, 5))

        #remove button    
        remove_button = ttk.Button(
            form_frame,
            text="Remover endereço",
            command=self.remove_selected_address
        )
        remove_button.grid(row=7, column=0, columnspan=2, sticky="ew")

        #close button
        close_button = ttk.Button(
            form_frame,
            text="Fechar",
            command=self.window.destroy
        )
        close_button.grid(row=8, column=0, columnspan=2, sticky="ew")

        #address name
        name_label = tk.Label(form_frame, text="Nome do endereço:")
        name_label.grid(row=0, column=0, sticky="w", pady=5)
        self.name_entry = ttk.Entry(form_frame)
        self.name_entry.grid(row=0, column=1, sticky="ew", pady=5)

        #street name
        street_label = tk.Label(form_frame, text="Logradouro:")
        street_label.grid(row=1, column=0, sticky="w", pady=5)
        self.street_entry = ttk.Entry(form_frame)
        self.street_entry.grid(row=1, column=1, sticky="ew", pady=5)
        
        #number
        number_label = tk.Label(form_frame, text="Número:")
        number_label.grid(row=2, column=0, sticky="w", pady=5)
        self.number_entry = ttk.Entry(form_frame)
        self.number_entry.grid(row=2, column=1, sticky="ew", pady=5)

        #neighborhood
        nh_label = tk.Label(form_frame, text="Bairro:")
        nh_label.grid(row=3, column=0, sticky="w", pady=5)
        self.neighborhood_entry = ttk.Entry(form_frame)
        self.neighborhood_entry.grid(row=3, column=1, sticky="ew", pady=5)

        #city
        city_label = tk.Label(form_frame, text="Cidade:")
        city_label.grid(row=4, column=0, sticky="w", pady=5)
        self.city_entry = ttk.Entry(form_frame)
        self.city_entry.grid(row=4, column=1, sticky="ew", pady=5)

        #state
        state_label = tk.Label(form_frame, text="Estado:")
        state_label.grid(row=5, column=0, sticky="w", pady=5)
        self.state_entry = ttk.Entry(form_frame)
        self.state_entry.grid(row=5, column=1, sticky="ew", pady=5)
    
    def load_address_list(self):
        self.address_list.delete(0, tk.END)

        self.addresses = load_addresses()
        
        for address in self.addresses:
            display_text = (
                f"{address['nome_exibicao']} - "
                f"{address['logradouro']}, {address['numero']}"
            )
            self.address_list.insert(tk.END, display_text)
    
    def save_address(self):
        nome_exibicao = self.name_entry.get()
        logradouro = self.street_entry.get()
        numero = self.number_entry.get()
        bairro = self.neighborhood_entry.get()
        cidade = self.city_entry.get()
        estado = self.state_entry.get()

        new_address = {
            "nome_exibicao": nome_exibicao,
            "logradouro": logradouro,
            "numero": numero,
            "bairro": bairro,
            "cidade": cidade,
            "estado": estado,               
        }

        try:
            address_save(new_address)
        except ValueError as e:
            messagebox.showerror("Erro de validação", str(e))
            return
        self.load_address_list()
        self.refresh_callback()
        self.clear_form()
        messagebox.showinfo("Sucesso", "Endereço cadastrado com sucesso.")
    
    def remove_selected_address(self):
        selection = self.address_list.curselection()
        if not selection:
            messagebox.showwarning("Aviso", "Selecione um endereço para remover.")
            return
        selected_index = selection[0]
        selected_address = self.addresses[selected_index]

        confirmation = messagebox.askyesno(
            "Confirmar remoção",
            f"Deseja remover o endereço '{selected_address['nome_exibicao']}'?"
        )
        if not confirmation:
            return
        try:
            remove_address(selected_address["id"])
        except ValueError as e:
            messagebox.showerror("Erro", str(e))
            return
        
        self.load_address_list()
        self.refresh_callback()
        messagebox.showinfo("Sucesso", "Endereço removido com sucesso.")

    def clear_form(self):
        self.name_entry.delete(0, tk.END)
        self.street_entry.delete(0, tk.END)
        self.number_entry.delete(0, tk.END)
        self.neighborhood_entry.delete(0, tk.END)
        self.city_entry.delete(0, tk.END)
        self.state_entry.delete(0, tk.END)
    
