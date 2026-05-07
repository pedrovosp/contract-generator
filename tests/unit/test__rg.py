import pytest
from app.Validators.validations import validate_rg

# success
def valid_rg():
    result = validate_rg("17624029")
    assert result == "17624029"

def test_valid_rg_with_space():
    result = validate_rg(" 17624029 ")
    assert result == "17624029"

#error
def test_empty_rg():
    with pytest.raises(ValueError):
        validate_rg("")

def test_rg_with_letters():
    with pytest.raises(ValueError):
        validate_rg("176240ab")

def test_rg_with_symbol():
    with pytest.raises(ValueError):
        validate_rg("176240#@")

def test_rg_long():
    with pytest.raises(ValueError):
        validate_rg("176240291")

def test_rg_short():
    with pytest.raises(ValueError):
        validate_rg("1762402")
