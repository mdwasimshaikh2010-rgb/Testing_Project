from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="GCP AI Document API")

class DocumentRequest(BaseModel):
    document_name: str
    document_text: str

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/process")
def process_document(request: DocumentRequest):
    # Demo processing. Production can call Vertex AI here.
    result = {
        "document": request.document_name,
        "summary": request.document_text[:120],
        "model": "vertex-ai-demo-v1"
    }
    return result
