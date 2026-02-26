import re

money = r"\$?[\d,]+\.\d{2}"


def parse_bill_table(text: str):
    """
    Robust hospital bill parser.
    Handles both row tables and broken column PDFs.
    """

    rows = []

    # -------- Pattern 1: normal table row --------
    pattern_row = re.compile(rf"\d{{2}}/\d{{2}}/\d{{2}}\s+(.*?)\s+\d+\s+{money}\s+({money})")

    for name, amount in pattern_row.findall(text):
        rows.append({"name": name.strip(), "amount": float(amount.replace("$", "").replace(",", ""))})

    if rows:
        return rows

    # -------- Pattern 2: vertical name + amount --------
    lines = [l.strip() for l in text.split("\n") if l.strip()]

    for i in range(len(lines) - 1):
        if re.fullmatch(money, lines[i + 1]):
            if not any(x in lines[i].lower() for x in ["total", "tax", "subtotal"]):
                rows.append({"name": lines[i], "amount": float(lines[i + 1].replace("$", "").replace(",", ""))})

    return rows
