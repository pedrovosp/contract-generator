import pytest
from datetime import date, timedelta
from app.Validators.validations import parse_initial_date

#Success tests
def test_valid_date():
    future_date = date.today() + timedelta(days=30)
    text = future_date.strftime("%d/%m/%Y")
    result = parse_initial_date(text)
    assert result == future_date
def test_valid_date_with_space():
    future_date = date.today() + timedelta(days=10)
    text = f" {future_date.strftime('%d/%m/%Y')} "
    result = parse_initial_date(text)
    assert result == future_date

#Error tests
def test_empty_date():
    with pytest.raises(ValueError):
        parse_initial_date("")
def test_wrong_format():
    with pytest.raises(ValueError):
        parse_initial_date("2025-01-01")
def test_non_numeric_date():
    with pytest.raises(ValueError):
        parse_initial_date("aa/bb/cccc")
def test_invalid_calendar_date():
    with pytest.raises(ValueError):
        parse_initial_date("31/02/2025")
