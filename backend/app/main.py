from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
# @app.get("/health") is a Python decorator. 
# It tells FastAPI to execute the function below when the application receives an HTTP GET request for /health.

def health_check():
    return {"status": "ok"}