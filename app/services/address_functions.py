import json
import os
     
PATH = "app/repositories/addresses.json"

def load_addresses():
    if not os.path.exists(PATH):
        return []

    with open(PATH, "r", encoding="utf-8") as f:
        return json.load(f)
    
def save_addresses(addresses):
    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(addresses, f, indent=4, ensure_ascii=False)

def generate_next_id(addresses):
    if not addresses:
        return "end_01"

    ids = []

    for address in addresses:
        full_id = address["id"]
        numeric_part = full_id.split("_")[1]
        numeric_part = int(numeric_part)
        ids.append(numeric_part)

    next_id = max(ids) + 1
    return f"end_{next_id:02d}"

def validate_address_fields(address):
    nome_exibicao = address.get("nome_exibicao","").strip()
    logradouro = address.get("logradouro", "").strip()
    numero = address.get("numero", "").strip()
    bairro = address.get("bairro", "").strip()
    cidade = address.get("cidade", "").strip()
    estado = address.get("estado", "").strip().upper()

    if not nome_exibicao:
        raise ValueError("O endereço precisa ter um nome.")
    if not logradouro:
        raise ValueError("O endereço precisa ter um logradouro.")
    if not numero:
        raise ValueError("O endereço precisa ter um número.")
    if not bairro:
        raise ValueError("O endereço precisa ter um bairro.")
    if not cidade:
        raise ValueError("O endereço precisa de uma cidade.")
    if not estado:
        raise ValueError("O endereço precisa de um estado.")
    if len(estado) != 2 or not estado.isalpha():
        raise ValueError("O estado deve conter exatamente 2 letras.")

    return {
        "nome_exibicao": " ".join(nome_exibicao.split()),
        "logradouro": " ".join(logradouro.split()),
        "numero": numero,
        "bairro": " ".join(bairro.split()),
        "cidade": " ".join(cidade.split()),
        "estado": estado,
    }

def build_address_placeholder(endereco: dict) -> str:
    logradouro = endereco.get("logradouro", "").strip()
    numero = endereco.get("numero", "").strip()
    bairro = endereco.get("bairro", "").strip()

    if not logradouro:
        raise ValueError("O endereço precisa ter logradouro.")
    if not numero:
        raise ValueError("O endereço precisa ter número.")
    if not bairro:
        raise ValueError("O endereço precisa ter bairro.")
    
    return f"{logradouro}, nº {numero}, bairro {bairro}"

def address_save(new_address):
    addresses = load_addresses()
    validate_address = validate_address_fields(new_address)

    validate_address["id"] = generate_next_id(addresses)
    validate_address["ativo"] = True

    addresses.append(validate_address)
    save_addresses(addresses)

def remove_address(address_id):
    addresses = load_addresses()

    address_exists = any(address["id"] == address_id for address in addresses)
    if not address_exists:
        raise ValueError("Endereço não encontrado.")
    filtered_addresses = [
        address for address in addresses
        if address["id"] != address_id
    ]
    save_addresses(filtered_addresses)

def get_active_addresses():
    addresses = load_addresses()
    return [address for address in addresses if address.get("ativo", False)]

def find_address_by_id(address_id):
    addresses = load_addresses()
    for address in addresses:
        if address.get("id") == address_id:
            return address
    raise ValueError("Endereço não encontrado.")

