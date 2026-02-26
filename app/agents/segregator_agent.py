from app.services.llm_service import ask_llm
from app.utils.json_parser import parse_json

DOC_TYPES = {"claim_forms", "cheque_or_bank_details", "identity_document", "itemized_bill", "discharge_summary", "prescription", "investigation_report", "cash_receipt", "other"}


async def classify_page(text: str):

    prompt = f"""
You are classifying pages of a medical insurance claim PDF.

Your task: assign EXACTLY ONE label.

Document types:
- claim_forms
- cheque_or_bank_details
- identity_document
- itemized_bill
- discharge_summary
- prescription
- investigation_report
- cash_receipt
- other

IMPORTANT DETECTION RULES:

itemized_bill:
- Contains a table of services
- Has columns like: DATE, DESCRIPTION, QTY, RATE, AMOUNT
- Has subtotal, tax, or total amount
- Many monetary values in rows

discharge_summary:
- Contains admission date & discharge date
- Contains diagnosis and hospital course

investigation_report:
- Contains lab test values (Hemoglobin, RBC, WBC, etc)

identity_document:
- Government ID or card format

If you see multiple money rows → itemized_bill

Return JSON only:
{{"type":"label"}}

PAGE:
{text[:4000]}
"""

    res = await ask_llm(prompt)

    # ---------- Step 1: Parse safely ----------
    data = parse_json(res, default={"type": "other"})
    label = data.get("type", "other")

    # ---------- Step 2: Normalize ----------
    label = label.strip().lower()

    if label not in DOC_TYPES:
        label = "other"

    # ---------- Step 3: Heuristic fallback ----------
    lowered = text.lower()

    # strong hospital bill indicators
    money_patterns = ["total", "amount", "balance", "grand total", "bill amount"]
    currency_symbols = ["$", "rs", "inr", "₹"]

    if label == "other":
        if any(word in lowered for word in money_patterns) and any(sym in lowered for sym in currency_symbols):
            return "itemized_bill"

        if "admission date" in lowered and "discharge date" in lowered:
            return "discharge_summary"

    # ---------- Step 4: Final ----------
    return label
