from fastapi import FastAPI

from app.routers.customers import router as customers_router

app = FastAPI()
app.include_router(customers_router)


@app.get("/health")
# @app.get("/health") is a Python decorator. 
# It tells FastAPI to execute the function below when the application receives an HTTP GET request for /health.

def health_check():
    return {"status": "ok"}