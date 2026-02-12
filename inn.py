def prepare_inn_list(raw_text: str) -> list:
    """
    Converts a multiline string of INNs into a clean list.

    Args:
        raw_text (str): INNs provided as a multiline string,
                        each INN on a separate line.

    Returns:
        list: A list of cleaned INN strings.
    """
    # Split by line breaks and remove empty lines
    return [inn.strip() for inn in raw_text.strip().split("\n") if inn.strip()]


# Multiline input containing Tax Identification Numbers
raw_inn_text = """
"""
