import re


def title_case(text):
    if not text:
        return text
    return " ".join(word.capitalize() for word in text.split())


def clean_doctor(name):
    if not name:
        return name
    name = re.sub(r",?\s*MD\.?", "", name, flags=re.IGNORECASE)
    name = name.replace(".", "")
    return title_case(name)


def clean_diagnosis(text):
    if not text:
        return text
    text = re.sub(r"\s*\(.*?\)", "", text)  # remove abbreviations
    return title_case(text.strip())
