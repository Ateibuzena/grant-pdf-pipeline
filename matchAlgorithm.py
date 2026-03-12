def match_calls(calls, business):
    """
    calls: list[dict] → cada dict tiene 'original_text', 'amount', etc.
    business: dict → al menos tiene 'sector'
    """
    matched = []

    for call in calls:
        text = call["original_text"].lower()
        if business["sector"].lower() in text:
            matched.append(call)

    return matched