import pytest
from app.Validators.validations import validate_energisa

#success
def test_valid_energisa():
    result = validate_energisa("123456789")
    assert result == "123456789"

def test_valid_energisa_with_space():
    result = validate_energisa(" 123456789 ")
    assert result == "123456789"

#errors
def test_empty_energisa():
    with pytest.raises(ValueError):
        validate_energisa("")

def test_energisa_with_letters():
    with pytest.raises(ValueError):
        validate_energisa("12345678a")

def test_energisa_with_symbols():
    with pytest.raises(ValueError):
        validate_energisa("12345678@")

def test_energisa_too_long():
    with pytest.raises(ValueError):
        validate_energisa("1234567890") # 10 numbers

def test_energisa_too_short():
    with pytest.raises(ValueError):
        validate_energisa("12345678") # 8 numbers