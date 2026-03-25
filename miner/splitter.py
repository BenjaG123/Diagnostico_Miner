import re


def split_identifier(name: str) -> list[str]:
    parts = [p for p in name.split("_") if p]
    words = []
    for part in parts:
        sub = re.findall(r"[A-Z]?[a-z]+|[A-Z]+(?=[A-Z][a-z]|\d|\b)|[A-Z]|\d+", part)
        if sub:
            words.extend(sub)
        else:
            words.append(part)
    return [w.lower() for w in words if len(w) > 1 and not w.isdigit()]
