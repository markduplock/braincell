def validate_page_title(title: str) -> str:

    if title:
        return title
    raise ValueError("Title cannot be empty")
