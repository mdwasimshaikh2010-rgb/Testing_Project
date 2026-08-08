from fastapi import FastAPI, BackgroundTasks
from pydantic import BaseModel
from app.routing import classify_intent
from app.ltm import get_user_ltm
from app.rag import retrieve_policy_context
from app.orchestrator import generate_response
from app.audit import async_llama_audit

app = FastAPI(title="OmniCare Engine")

class RequestModel(BaseModel):
    user_id: str
    prompt: str

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/chat")
def process_request(data: RequestModel, background_tasks: BackgroundTasks):
    intent = classify_intent(data.prompt)
    ltm_data = get_user_ltm(data.user_id)
    rag_data = retrieve_policy_context(data.prompt)
    
    answer = generate_response(data.prompt, ltm_data, rag_data)
    
    # Run self-hosted Llama audit asynchronously
    background_tasks.add_task(async_llama_audit, data.user_id, data.prompt, answer)
    
    return {
        "intent": intent,
        "response": answer
    }
