from fastapi import APIRouter, UploadFile, File, Form
from app.graph.workflow import run_workflow

router = APIRouter()

@router.post("/process")
async def process_claim(claim_id: str = Form(...), file: UploadFile = File(...)):
    result = await run_workflow(claim_id, file)
    return result