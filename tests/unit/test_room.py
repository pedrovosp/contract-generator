import pytest
from app.Validators.validations import validate_room

#success
def test_valid_room():
    result = validate_room("02")
    assert result == "02"

def test_valid_room_with_space():
    result = validate_room(" 02 ")
    assert result == "02"

#errors
def test_empty_room():
    with pytest.raises(ValueError):
        validate_room("")

def test_room_with_letters():
    with pytest.raises(ValueError):
        validate_room("0a")

def test_room_with_symbols():
    with pytest.raises(ValueError):
        validate_room("1#")

def test_room_too_long():
    with pytest.raises(ValueError):
        validate_room("019")

def test_room_too_short():
    with pytest.raises(ValueError):
        validate_room("0") 