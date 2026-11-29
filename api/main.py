from fastapi import FastAPI, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from services.reviewer import review_code
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Auto Code Review")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Issue(BaseModel):
    problem: str
    line: int
    solution: str


class ReviewResponse(BaseModel):
    issues: List[Issue]
    raw_output: Optional[str] = None
    error: Optional[str] = None


class CodeRequest(BaseModel):
    code: str


# Endpoint for text/JSON code review
@app.post("/review", response_model=ReviewResponse)
async def review_text(request: CodeRequest):
    if not request.code.strip():
        raise HTTPException(status_code=400, detail="No code provided")

    try:
        parsed = review_code(request.code)
        return parsed
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error during review: {e}")


# Endpoint for file upload
@app.post("/review_file", response_model=ReviewResponse)
async def review_file(file: UploadFile):
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file uploaded")

    try:
        code = (await file.read()).decode("utf-8", errors="ignore")
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Could not read file: {e}")

    try:
        parsed = review_code(code)
        return parsed
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error during review: {e}")
