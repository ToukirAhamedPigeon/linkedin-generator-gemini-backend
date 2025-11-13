from dotenv import load_dotenv
import os
# Load .env variables
load_dotenv()

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.generator import generate_post
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(title="LinkedIn Post Generator")

origins = [
    "http://localhost:3000",  # your frontend origin
    "http://127.0.0.1:3000",
    "https://linkedinpost.pigeonic.com",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,        # allow these origins
    allow_credentials=True,
    allow_methods=["*"],          # allow all HTTP methods
    allow_headers=["*"],          # allow all headers
)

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
