from app.services.llm_service import ask_llm
from app.utils.json_parser import parse_json


async def extract_identity(pages):
    text = "\n".join(pages)

    prompt = f"""
You are an information extraction system for identity documents in medical claims.

Extract ONLY patient identity details.

Rules:
- Do not guess missing values
- If field missing → null
- Normalize date format → YYYY-MM-DD
- Extract only patient data

Return JSON:
{{
 "patient_name": string | null,
 "dob": string | null,
 "id_number": string | null,
 "policy_number": string | null
}}

TEXT:
{text}
"""

    return parse_json(await ask_llm(prompt), default={})
