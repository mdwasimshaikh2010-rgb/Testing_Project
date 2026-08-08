from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="AWS AI Prediction API")

class Request(BaseModel):
    age: int
    income: float
    score: float

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/predict")
def predict(request: Request):
    # Demo inference logic; replace with a real SageMaker/model endpoint.
    risk = "high" if request.score < 600 else "low"
    return {"prediction": risk, "model_version": "v1"}
