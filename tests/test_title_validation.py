import pytest
from page_validation import validate_page_title

def test_empty_title() -> None:
    text = ""
    with pytest.raises(ValueError):
        validate_page_title(text)

def test_valid_title() -> None:
    text = "This is a valid title"
    assert validate_page_title(text) == text
