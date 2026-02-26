from app.services.llm_service import ask_llm
from app.utils.json_parser import parse_json
from app.utils.bill_parser import parse_bill_table
import re


def extract_total(text):
    match = re.search(r"Total Amount:\s*\$?([\d,.]+)", text)
    if match:
        return float(match.group(1).replace(",", ""))
    return None


async def extract_bill(pages):
    text = "\n".join(pages)

    # deterministic parsing
    rows = parse_bill_table(text)
    total = extract_total(text)

    if not rows:
        return {"items": [], "total_amount": total}

    prompt = f"""
Clean these hospital bill item names.
Do NOT change amounts.

Rows:
{rows}

Return JSON:
{{"items":[{{"name":string,"amount":number}}]}}
"""

    result = parse_json(await ask_llm(prompt), default={"items": []})
    result["total_amount"] = total

    return result
