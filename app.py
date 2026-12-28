
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to DevDeploy Project"}

@app.get("/notes")
def get_notes():
    return [
        {"id": 1, "title": "First note"},
        {"id": 2, "title": "Second note"}
    ]

@app.get("/health")
def health():
    return {"status": "Application is running"}
