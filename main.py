from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="MAZAISARD")

class ResearchRequest(BaseModel):
    question: str

@app.get("/")
def home():
    return {"message": "MAZAISARD Backend is running"}

@app.post("/research")
def research(request: ResearchRequest):
    return {
        "question": request.question,
        "status": "received",
        "message": "Research request received successfully."
    }
