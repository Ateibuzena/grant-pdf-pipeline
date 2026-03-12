def group_calls(lines):
    calls = []
    actual  = []

    for line in lines:
        if line.strip() == "":
            if actual:
                calls.append(" ".join(actual))
                actual = []
        else:
            actual.append(line)
    if actual:
        calls.append(" ".join(actual))

    return calls
        
