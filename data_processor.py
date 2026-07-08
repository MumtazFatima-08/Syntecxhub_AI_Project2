def clean_text(text):
    """Converts text to lowercase and strips extra spaces."""
    if not text:
        return ""
    return text.lower().strip()