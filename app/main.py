from fastapi import FastAPI

app = FastAPI()

app.get("/fraud_detection")
def fraud_detection():
    return {"fraud": 1}

