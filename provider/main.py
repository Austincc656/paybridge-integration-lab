
from fastapi import FastAPI

app = FastAPI(title="PayBridge API")


@app.get("/health")
def health_check():
    return {
        "service": "PayBridge",
        "status": "operational"
    }
