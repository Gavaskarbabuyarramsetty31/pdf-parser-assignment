from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="Tri9T AI Engineering Assignment",
    description="CT-200 Document Parser API",
    version="1.0.0"
)

app.include_router(router)

@app.get("/")
def root():
    return {
        "message": "Welcome to Tri9T AI Assignment 🚀",
        "status": "Running"
    }