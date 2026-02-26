from app.services.llm_service import ask_llm
from app.utils.json_parser import parse_json


async def extract_discharge(pages):
    text = "\n".join(pages)

    prompt = f"""
You extract hospitalization details from a discharge summary.

Definitions:
Diagnosis → final confirmed medical condition
Admission date → hospital entry date
Discharge date → hospital exit date
Doctor → attending physician who signed discharge

Rules:
- Ignore prescription pages
- Ignore investigation reports
- Extract only final diagnosis, not symptoms
- Normalize dates YYYY-MM-DD
- Missing fields → null

Return STRICT JSON:
{{
 "diagnosis": string | null,
 "admission_date": string | null,
 "discharge_date": string | null,
 "doctor_name": string | null
}}

DOCUMENT TEXT:
{text}
"""
    return parse_json(await ask_llm(prompt), default={})
