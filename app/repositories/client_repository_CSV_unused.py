import csv
import os
from datetime import date

class ClientRepository:
    HEADER = [
        "nome",
        "cpf",
        "rg",
        "telefone",
        "unidade",
        "energisa",
        "data_inicial",
        "valor",
        "dia_vencimento",
        "endereco",
        "data_criacao",
    ]

    def __init__(self, base_dir: str):
        self.base_dir = base_dir
        self.clients_dir = os.path.join(base_dir, "Clientes")
        self.file_path = os.path.join(self.clients_dir, "clientes.csv")

        os.makedirs(self.clients_dir, exist_ok=True)
        self._ensure_file_exists()

        def _ensure_file_exists(self):
            if not os.path.exists(self.file_path):
                with open(self.fil_path, mode="w", newline="", encoding="utf-8") as file:
                    writer = csv.writer(file, delimiter=";")
                    writer.writerow(self.HEADER)

        def save(self, client_data: dict):
            row = [
                client_data["nome"],
                client_data["cpf"],
                client_data["rg"],
                client_data["telefone"],
                client_data["unidade"],
                client_data["energisa"],
                client_data["data_inicial"],
                client_data["valor"],
                client_data["endereco"],
                client_data["data_criacao"],
                client_data.get("data_criacao", date.today().strftime("%d/%m/%Y")),
            ]

            with open(self.fil_path, mode="a", newline="", encoding="utf=8") as file:
                writer = csv.writer(file, delimiter=";")
                writer.writerow(row)

