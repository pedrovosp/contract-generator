import json
import os

PATH = "app/repositories/owners.json"

def load_owners():
    if not os.path.exists(PATH):
        return []
    
    with open(PATH, "r", encoding="utf-8") as f:
        return json.load(f)
    
def save_owners(owners):
    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(owners, f, indent=4, ensure_ascii=False)
    
def generate_next_owner_id(owners):
    if not owners:
        return "owner_01"
    ids = []

    for owner in owners:
        full_id = owner["id"]
        numeric_part = full_id.split("_")[1]
        numeric_part = int(numeric_part)
        ids.append(numeric_part)

    next_id = max(ids) + 1
    return f"owner_{next_id:02d}"

def validate_owner_fields(owner):
    nome = owner.get("nome", "").strip()
    nacionalidade = owner.get("nacionalidade", "").strip()
    estado_civil = owner.get("estado_civil", "").strip()
    rg = owner.get("rg", "").strip()
    cpf = owner.get("cpf", "").strip()
    pix = owner.get("pix", "").strip()

    if not nome:
        raise ValueError("O locador precisa ter um nome.")
    if not nacionalidade:
        raise ValueError("O locador precisa ter uma nacionalidade.")
    if not estado_civil:
        raise ValueError("O locador precisa ter um estado civil.")
    if not rg:
        raise ValueError("O locador precisa ter um RG.")
    if not cpf:
        raise ValueError("O locador precisa ter um CPF.")
    if not pix:
        raise ValueError("O locador precisa ter um PIX.")
    
    return {
        "nome": " ".join(nome.split()),
        "nacionalidade": " ".join(nacionalidade.split()),
        "estado_civil": " ".join(estado_civil.split()),
        "rg": " ".join(rg.split()),
        "cpf": " ".join(cpf.split()),
        "pix": " ".join(pix.split()),
    }

def owner_save(new_owner):
    owners = load_owners()
    validate_owner = validate_owner_fields(new_owner)

    validate_owner["id"] = generate_next_owner_id(owners)
    validate_owner["ativo"] = True
    validate_owner["padrao"] = len(owners) == 0

    owners.append(validate_owner)
    save_owners(owners)

def get_active_owners():
    owners = load_owners()
    return [owner for owner in owners if owner.get("ativo", False)]

def get_default_owner():
    owners = load_owners()

    for owner in owners:
        if owner.get("padrao", False):
            return owner
    return None

def set_default_owner(owner_id):
    owners = load_owners()

    owner_exist = any(owner["id"] == owner_id for owner in owners)
    if not owner_exist:
        raise ValueError("Locador não encontrado.")
    
    for owner in owners:
        owner["padrao"] = owner["id"] == owner_id

    save_owners(owners)

def remove_owner(owner_id):
    owners = load_owners()

    owner_exist = any(owner["id"] == owner_id for owner in owners)
    if not owner_exist:
        raise ValueError("Locador não encontrado.")
    
    remove_owner = None
    filtered_owners = []

    for owner in owners:
        if owner["id"] == owner_id:
            remove_owner = owner
        else:
            filtered_owners.append(owner)
    if remove_owner and remove_owner.get("padra", False) and filtered_owners:
        for owner in filtered_owners:
            owner["padra"] = False
        filtered_owners[0]["padrao"] = True

    save_owners(filtered_owners)