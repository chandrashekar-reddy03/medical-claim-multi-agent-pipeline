from app.agents.segregator_agent import classify_page
from app.agents.id_agent import extract_identity
from app.agents.discharge_agent import extract_discharge
from app.agents.bill_agent import extract_bill
from app.utils.normalizer import title_case, clean_doctor, clean_diagnosis


async def segregator_node(state):
    classified = {}

    for page in state["pages"]:
        doc_type = await classify_page(page["text"])
        classified.setdefault(doc_type, []).append(page["text"])

    return {"classified": classified}


async def id_node(state):
    pages = state.get("classified", {}).get("identity_document", [])
    id_data = await extract_identity(pages) if pages else {}
    return {"id_data": id_data}


async def discharge_node(state):
    pages = state.get("classified", {}).get("discharge_summary", [])
    discharge_data = await extract_discharge(pages) if pages else {}
    return {"discharge_data": discharge_data}


async def bill_node(state):
    pages = state.get("classified", {}).get("itemized_bill", [])
    bill_data = await extract_bill(pages) if pages else {}
    return {"bill_data": bill_data}


async def aggregator_node(state):
    id_data = state.get("id_data", {})
    discharge_data = state.get("discharge_data", {})
    bill_data = state.get("bill_data", {})

    result = {
        "claim_id": state["claim_id"],
        "patient": {
            "name": title_case(id_data.get("patient_name")),
            "date_of_birth": id_data.get("dob"),
            "id_number": id_data.get("id_number"),
            "policy_number": id_data.get("policy_number"),
        },
        "hospitalization": {
            "diagnosis": clean_diagnosis(discharge_data.get("diagnosis")),
            "admission_date": discharge_data.get("admission_date"),
            "discharge_date": discharge_data.get("discharge_date"),
            "attending_physician": clean_doctor(discharge_data.get("doctor_name")),
        },
        "billing": {
            "total_amount": bill_data.get("total_amount"),
            "line_items": bill_data.get("items", []),
        },
    }

    return {"result": result}
