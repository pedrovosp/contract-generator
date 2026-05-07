import app.Validators.validations as val
from datetime import date

def validate_contract(data: dict) -> dict:
    validated = {}

    validated["name"] =  val.validate_client_name(data["name"])
    validated["phone"] = val.validate_phone(data["phone"])
    validated["cpf"] = val.validate_cpf(data["cpf"])
    validated["rg"] = val.validate_rg(data["rg"])
    validated["room"] = val.validate_room(data["room"])
    validated["energia"] = val.validate_energia(data["energia"])
    validated["rent_cents"] = val.validate_rent(data["rent_cents"])
    validated["initial_date"] = val.parse_initial_date(data["initial_date"])
    validated["rent_due_date"] = val.validate_rent_due_day(data["rent_due_date"])

    if validated["initial_date"] < date.today():
        raise ValueError("A data inicial não pode ser no passado.")
    
    return validated