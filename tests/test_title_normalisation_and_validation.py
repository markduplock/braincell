import pytest
from text_normalisation import remove_surrounding_whitespace
from page_validation import validate_page_title

def test_reject_title_whitespace_normalise_validate() -> None:
    text: str = " "
    normalised_text = remove_surrounding_whitespace(text)

    assert normalised_text == ""

    with pytest.raises(ValueError):
        validate_page_title(normalised_text)
