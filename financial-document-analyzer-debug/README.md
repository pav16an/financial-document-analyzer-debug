# Financial Document Analyzer

## Overview
This API accepts a financial PDF and returns an AI-assisted analysis using CrewAI. It extracts text from the PDF, injects it into a CrewAI task, and returns a structured analysis response.

## Setup
Install dependencies:
```sh
pip install -r requirements.txt
```

Set environment variables:
```sh
set OPENAI_API_KEY=your_key_here
```

Optional model override:
```sh
set OPENAI_MODEL=gpt-4o-mini
```

## Run
```sh
uvicorn main:app --reload
```

## API Documentation
Base URL:
```
http://127.0.0.1:8000/
```

### Health Check
```
GET /
```
Response:
```json
{"message": "Financial Document Analyzer API is running"}
```

### Analyze Document
```
POST /analyze
```
Form fields:
- `file`: PDF file (required)
- `query`: optional text query (default: "Analyze this financial document for investment insights")

Success Response (example):
```json
{
  "status": "success",
  "query": "Analyze this financial document for investment insights",
  "analysis": "...",
  "file_processed": "financial-document-analyzer-debug\data\TSLA-Q2-2025-Update.pdff"
}
```

## Bugs Found And Fixes
1. Undefined LLM instance  
Cause: `llm = llm` referenced an undefined variable, crashing imports.  
Fix: Create a real `LLM` instance with a default model and temperature.

2. Incompatible CrewAI import and tool wiring  
Cause: Used `from crewai.agents import Agent` and `tool=[...]` instead of `tools=[...]`.  
Fix: Switched to `from crewai import Agent, LLM` and correct parameter names.

3. Broken PDF loader  
Cause: `Pdf(...)` referenced a non-existent class.  
Fix: Replaced with `pypdf.PdfReader` and robust text extraction.

4. Task name collision with FastAPI endpoint  
Cause: Task object and route handler shared the same name, overwriting the task reference.  
Fix: Renamed the task object to `analyze_financial_document_task`.

5. File path not passed to CrewAI  
Cause: `kickoff()` only passed the query; tasks had no document context.  
Fix: Pass `file_path` and extracted `document_text` into `kickoff()`.

6. `crewai_tools` import error  
Cause: `crewai_tools` was not installed.  
Fix: Removed tool decorators and passed `document_text` directly into the task prompt.

7. Missing dependency for uploads  
Cause: FastAPI file upload requires `python-multipart`.  
Fix: Added `python-multipart==0.0.20` to `requirements.txt`.

8. Dependency conflicts in the original requirements  
Cause: Over-pinned and conflicting versions prevented installation.  
Fix: Replaced with a minimal, compatible dependency set.

## Notes
- PDFs are parsed with `pypdf`.
- If analysis fails, verify the PDF has selectable text and your API key is set.
