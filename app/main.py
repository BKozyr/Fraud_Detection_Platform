from fastapi import FastAPI

from app.routers import transactions

app = FastAPI()

app.include_router(transactions.router)

@app.get("/running")
def check_app():
    return {"status": "ok"}