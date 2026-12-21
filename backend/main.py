
from fastapi import FastAPI

# Create our FastAPI application
app = FastAPI(
    title="NexaDesk AI",
    description="Enterprise AI Knowledge and Support Workflow Agent",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to NexaDesk AI!",
        "status": "Running",
        "project": "Enterprise AI Knowledge and Support Workflow Agent"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "NexaDesk AI"
    }
