import pytest
from app.Validators.validations import validate_client_name

#sucess
def test_valid_name():
    result = validate_client_name("João da Silva")
    assert result == "João da Silva"

#error
def test_empty_name():
    with pytest.raises(ValueError):
        validate_client_name("")
def test_single_word_name():
    with pytest.raises(ValueError):
        validate_client_name("João")
def test_name_with_number():
    with pytest.raises(ValueError):
        validate_client_name("J0123ão")
