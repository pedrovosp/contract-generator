import pytest
from app.Validators.validations import validate_cpf

#success
def test_valid_cpf():
    result = validate_cpf("52998224725")
    assert result == "52998224725"

def test_valid_cpf_with_space():
    result = validate_cpf(" 52998224725 ")
    assert result == "52998224725"

#error
def test_empty_cpf():
    with pytest.raises(ValueError):
        validate_cpf("")
    
def test_cpf_with_letters():
    with pytest.raises(ValueError):
        validate_cpf("039643181ab")

def test_cpf_too_short():
    with pytest.raises(ValueError):
        validate_cpf("039643181") # 9 digits

def test_cpf_too_long():
    with pytest.raises(ValueError):
        validate_cpf("0396431810800") # 13 digits

def test_cpf_all_same_digit():
    with pytest.raises(ValueError):
        validate_cpf("11111111111")

def test_pcf_invalid_checksum():
    with pytest.raises(ValueError):
        validate_cpf("12345678900")