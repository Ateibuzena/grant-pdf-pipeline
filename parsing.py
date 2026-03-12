import re

def parse_calls(text):
    amount = None

    match = re.search(r"(\d+[\.,]?\d*)\s*(k|€|euros)?", text)
    if match:
        value = match.group(1).replace(".", "").replace(",", ".")
        amount = float(value)
        unit = match.group(2)

        if unit and unit.lower() == "k":
            amount *= 1000

    result = {
        "original_text": text,
        "amount": amount
    }

    return result