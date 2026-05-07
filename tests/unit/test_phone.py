import pytest
from app.Validators.validations import validate_phone

#success
def test_valid_phone_11_digits():
    result = validate_phone("11987654321")
    assert result == "11987654321"

def test_valid_phone_with_space():
    result = validate_phone(" 11987654321 ")
    assert result == "11987654321"

#errors
def test_empty_phone():
    with pytest.raises(ValueError):
        validate_phone("")

def test_phone_with_letters():
    with pytest.raises(ValueError):
        validate_phone("11987abc321")

def test_phone_with_symbols():
    with pytest.raises(ValueError):
        validate_phone("11#$7654321")

def test_phone_too_long():
    with pytest.raises(ValueError):
        validate_phone("119987654321") # 12 numbers

def test_phone_too_short():
    with pytest.raises(ValueError):
        validate_phone("1198765432") # 10 numbers

def test_phone_nine_as_third():
    with pytest.raises(ValueError):
        validate_phone("11087654321")