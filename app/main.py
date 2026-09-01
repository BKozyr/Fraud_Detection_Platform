from fastapi import FastAPI

from app.routers import transactions
from app.routers import fraud

app = FastAPI()

app.include_router(transactions.router)
app.include_router(fraud.router)

@app.get("/running")
def check_app():
    return {"status": "ok"}