# Medical Claim Multi‑Agent Document Processing Pipeline

## Overview

This project is a multi‑agent document processing system designed to convert unstructured medical insurance claim PDFs into a structured JSON response.

A single claim may contain multiple document types in random order such as:

* Identity document
* Discharge summary
* Itemized hospital bill
* Investigation reports
* Prescriptions

Instead of relying on one large prompt, the system uses a **LangGraph multi‑agent workflow** where each agent specializes in one task. This significantly improves extraction accuracy, reliability, and scalability.

---

## Architecture

**Flow:**

PDF → OCR/Text → Segregator Agent → Specialized Extraction Agents → Aggregator → Structured JSON

### Key Idea

First determine *what the page is*, then send it to the correct expert agent.

This prevents model confusion and reduces hallucinations.

---

## Agents

### 1. Segregator Agent

Classifies each page into exactly one document type:

* identity_document
* discharge_summary
* itemized_bill
* prescription
* investigation_report
* other

Uses a hybrid approach:

* LLM classification
* Rule‑based fallback heuristics (currency patterns, admission/discharge keywords)

This guarantees routing reliability even when the model misclassifies.

---

### 2. Identity Agent

Extracts patient details:

* patient_name
* dob
* id_number
* policy_number

---

### 3. Discharge Agent

Extracts hospitalization details:

* diagnosis
* admission_date
* discharge_date
* doctor_name

---

### 4. Billing Agent

Extracts financial information:

* line_items (service + amount)
* total_amount

---

### 5. Aggregator Node

Combines outputs from all agents into a unified claim schema.

---

## Example Output

```json
{
  "claim_id": "1234",
  "patient": {
    "name": "John Michael Smith",
    "date_of_birth": "1985-03-15",
    "id_number": "ID-987-654-321",
    "policy_number": null
  },
  "hospitalization": {
    "diagnosis": "Community Acquired Pneumonia",
    "admission_date": "2025-01-20",
    "discharge_date": "2025-01-25",
    "attending_physician": "Dr Sarah Johnson"
  },
  "billing": {
    "total_amount": 6418.65,
    "line_items": []
  }
}
```

---

## Tech Stack

* FastAPI
* LangGraph
* Python AsyncIO
* Ollama (Llama 3.2 local LLM)
* Optional Gemini API

---

## Project Structure

```
app/
 ├── agents/
 │    ├── segregator_agent.py
 │    ├── id_agent.py
 │    ├── discharge_agent.py
 │    └── bill_agent.py
 │
 ├── graph/
 │    └── workflow.py
 │
 ├── services/
 │    └── llm_service.py
 │
 ├── utils/
 │    └── json_parser.py
 │
 ├── routers/
 │    └── claim_router.py
 │
 └── main.py
```

---

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 2. Run Ollama Model

```bash
ollama pull llama3.2
ollama serve
```

---

### 3. Environment Variables

Create `.env`

```
OLLAMA_URL=http://localhost:11434
MODEL_NAME=llama3.2
GEMINI_API_KEY=optional
```

---

### 4. Start API

```bash
uvicorn app.main:app --reload
```

API runs at:

```
http://localhost:8000/docs
```

---

## API Endpoint

### Process Claim

```
POST /claims/process
```

Upload claim PDF and receive structured JSON response.

---

## Design Decisions

* Multi‑agent instead of single prompt
* Strict JSON contracts per agent
* Safe JSON parsing for LLM output
* Deterministic routing fallback
* Stateless workflow nodes
* Horizontally scalable architecture

---

## Why This Approach

A single LLM prompt must classify, understand medical context, and extract structured data simultaneously. This causes errors.

Splitting the task into specialized agents:

* improves accuracy
* isolates failures
* simplifies debugging
* allows easy extension

---

## Future Improvements

* Add prescription extraction agent
* Add confidence scoring
* Add human‑in‑the‑loop validation
* Store outputs in database

---

