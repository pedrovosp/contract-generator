from datetime import date
from app.Validators.cpf import isCpfValid

def parse_initial_date(text: str) -> date:
    if not text:
        raise ValueError("Data inicial em branco.")   
    text = text.strip()
    parts = text.split("/")
    if len(parts) != 3:
        raise ValueError("Formato de data inválido. Use DD/MM/AAAA.")   
    day_str, month_str, year_str = parts
    if not (day_str.isdigit() and month_str.isdigit() and year_str.isdigit()):
        raise ValueError("A data deve conter apenas números.")
    
    day = int(day_str)
    month = int(month_str)
    year = int(year_str)

    parsed_date = date(year, month, day)

    return parsed_date
    
def validate_client_name(name:str) -> str:
    if not name or not name.strip():
        raise ValueError("Nome não pode estar em branco.")  
      
    name = " ".join(name.split())
    for char in name:
        if char != " " and not char.isalpha():
            raise ValueError("O nome deve conter apenas letras.")
    if len(name.split()) < 2:
        raise ValueError("Informe nome e sobrenome.")
    return name

def validate_phone(phone:str) -> str:
    phone = phone.strip()
    if not phone:
        raise ValueError("O telefone não pode estar em branco.")
    if not phone.isdigit():
        raise ValueError("O telefone deve conter apenas números.")
    if len(phone) != 11:
        raise ValueError("O telefone deve conter 11 dígitos.")
    if phone[2] != "9":
        raise ValueError("Confira o número digitado.")
    return phone
    
def validate_cpf(cpf_text: str) -> str:
    if not cpf_text or not cpf_text.strip():
        raise ValueError("CPF em branco.")
    
    cpf_text = cpf_text.strip()
    if not cpf_text.isdigit():
        raise ValueError("CPF deve conter apenas números.")
    if not isCpfValid(cpf_text):
        raise ValueError("CPF inválido.")
    return cpf_text

def validate_rg(rg: str) -> str:
    if not rg or not rg.strip():
        raise ValueError("O RG não pode estar em branco.")
    
    rg = rg.strip()
    if not rg.isdigit():
        raise ValueError("O RG deve conter apenas números.")
    if len(rg) < 6:
        raise ValueError("O RG deve conter no mínimo 6 dígitos.")
    return rg

def validate_room(room: str) -> str:
    if not room or not room.strip():
        raise ValueError("'Número da quitinete' não pode estar vazio.")
    room = room.strip()
    if not room.isdigit():
        raise ValueError("'Número da quitinete' deve conter apenas números.")
    if len(room) != 2:
        raise ValueError("'Número da quitinete' deve conter dois números.")
    return room

def validate_energia(energia: str) -> str:
    energia = energia.strip()
    if not energia:
        raise ValueError("A unidade consumidora não pode estar vazia.")
    if not energia.isdigit():
        raise ValueError("A unidade consumidora deve conter apenas números.")
    if len(energia) != 9:
        raise ValueError("A unidade consumidora deve conter 9 dígitos.")
    return energia

def validate_rent(rent_cents:int) -> int:
    if not isinstance(rent_cents, int):
        raise ValueError("Valor do aluguel inválido.")
    if rent_cents <= 0:
        raise ValueError("O valor do aluguel deve ser maior que zero.")
    return rent_cents

def validate_rent_due_day(rent_due: str) -> str:
    if not rent_due:
        raise ValueError("O dia do vencimento não deve estar em branco.")
    if not rent_due.isdigit():
        raise ValueError("O dia do vencimento deve conter apenas números.")
    rent_due = int(rent_due)
    if rent_due < 1 or rent_due > 31:
        raise ValueError("O dia do vencimento deve ser entre 01 e 31.")
    return rent_due