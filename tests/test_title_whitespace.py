from text_normalisation import remove_surrounding_whitespace

def test_remove_surrounding_whitespace():
    text = "  This is   a Title  "
    expected = "This is   a Title"
    assert remove_surrounding_whitespace(text) == expected
