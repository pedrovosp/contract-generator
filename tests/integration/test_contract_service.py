import pytest
from datetime import date, timedelta
from app.Services.contract_service import validate_contract

def valid_data():
    return {
        "name": "Pedro Victor",
        "cpf": "12345678909",
        "rg": "12345678",
        "room": "02",
        "phone": "11999999999",
        "initial_date": "01/01/2026",
        "energisa": "123456789",
        "rent_cents": 150000,
        "current_date": (date.today() + timedelta(days=1)).strftime("%d/%m/%Y"),
    }
    
def test_create_contract_success():
    result = validate_contract(valid_data())

    assert result["rent_cents"] == 150000
    assert isinstance(result["current_date"], date)

def test_current_date_in_past():
    data = valid_data()
    data["current_date"] = "01/01/2000"
    
    with pytest.raises(ValueError):
        validate_contract(data)

def test_create_contract_invalid_rent():
    with pytest.raises(ValueError):
        validate_contract({
            "name": "Pedro Victor",
            "cpf": "12345678909",
            "rg": "12345678",
            "room": "02",
            "phone": "11999999999",
            "initial_date": "01/01/2026",
            "energisa": "123456789",
            "rent_cents": 0,
            "current_date": (date.today() + timedelta(days=1)).strftime("%d/%m/%Y")
        })

