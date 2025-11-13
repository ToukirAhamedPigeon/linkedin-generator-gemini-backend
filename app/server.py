from dotenv import load_dotenv
import os
# Load .env variables
load_dotenv()

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.generator import generate_post


app = FastAPI(title="LinkedIn Post Generator")

class GenerateRequest(BaseModel):
    topic: str
    language: str = "English"

class GenerateResponse(BaseModel):
    post: str

@app.post("/generate", response_model=GenerateResponse)
async def generate(req: GenerateRequest):
    try:
        if len(req.topic.strip()) < 2:
            raise HTTPException(status_code=400, detail="Topic too short.")
        post_text = generate_post(req.topic, req.language)
        return {"post": post_text}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Generation failed: {e}")
