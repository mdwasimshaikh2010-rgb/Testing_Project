import json, os
import joblib
import redis
import psycopg2
from fastapi import FastAPI, HTTPException
from prometheus_fastapi_instrumentator import Instrumentator
from pydantic import BaseModel, Field

ENV=os.getenv("APP_ENV","dev")
MODEL_PATH=os.getenv("MODEL_PATH","/models/model.joblib")
REDIS_URL=os.getenv("REDIS_URL","redis://redis:6379/0")
DB_URL=os.getenv("DATABASE_URL","postgresql://mlops:mlops@postgres:5432/mlops")

app=FastAPI(title="Real-Time AI Prediction API",version="1.0.0")
Instrumentator().instrument(app).expose(app)
model=None
version="unknown"

class PredictionRequest(BaseModel):
    age:int=Field(ge=18,le=100)
    income:float=Field(gt=0)
    credit_score:int=Field(ge=300,le=850)
    tenure:int=Field(ge=0,le=50)

@app.on_event("startup")
def load():
    global model,version
    artifact=joblib.load(MODEL_PATH)
    model=artifact["model"]
    version=artifact["version"]

@app.get("/health")
def health():
    return {"status":"healthy","environment":ENV,"model_version":version}

@app.get("/ready")
def ready():
    try:
        if model is None: raise Exception("model not loaded")
        redis.Redis.from_url(REDIS_URL).ping()
        with psycopg2.connect(DB_URL) as c:
            with c.cursor() as cur: cur.execute("SELECT 1")
        return {"status":"ready"}
    except Exception as e:
        raise HTTPException(status_code=503,detail=str(e))

@app.post("/predict")
def predict(r:PredictionRequest):
    cache=redis.Redis.from_url(REDIS_URL,decode_responses=True)
    key="prediction:"+json.dumps(r.model_dump(),sort_keys=True)
    old=cache.get(key)
    if old:
        result=json.loads(old)
        result["cached"]=True
        return result

    x=[[r.age,r.income,r.credit_score,r.tenure]]
    p=int(model.predict(x)[0])
    probability=float(max(model.predict_proba(x)[0]))
    result={
        "prediction":"APPROVE" if p==1 else "REVIEW",
        "probability":round(probability,4),
        "model_version":version,
        "environment":ENV,
        "cached":False
    }
    cache.setex(key,300,json.dumps(result))

    try:
        with psycopg2.connect(DB_URL) as c:
            with c.cursor() as cur:
                cur.execute(
                    "INSERT INTO prediction_audit(age,income,credit_score,tenure,prediction,probability,model_version) VALUES (%s,%s,%s,%s,%s,%s,%s)",
                    (r.age,r.income,r.credit_score,r.tenure,result["prediction"],result["probability"],version)
                )
    except Exception as e:
        print("audit warning:",e)
    return result
