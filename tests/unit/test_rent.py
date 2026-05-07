import pytest
from app.Validators.validations import validate_rent

# success
def test_valid_rent():
    result = validate_rent(1500)
    assert result == 1500

# errors
def test_zero_rent():
    with pytest.raises(ValueError):
        validate_rent(0)

def test_rent_with_letters():
    with pytest.raises(ValueError):
        validate_rent("15a0")

def test_rent_with_symbols():
    with pytest.raises(ValueError):
        validate_rent(1.500)

def test_negative_rent():
    with pytest.raises(ValueError):
        validate_rent(-1500)

def test_none_rent():
    with pytest.raises(ValueError):
        validate_rent(None)