from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from api.inference import load, score

app = FastAPI(title="Zero-Shot AI Text Detector")

# allows frontend (different origin) to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class TextInput(BaseModel):
    text: str


@app.on_event("startup")
def startup():
    """Load model once when server starts. Not on every request."""
    load()


@app.post("/detect")
def detect(body: TextInput):
    if not body.text or len(body.text.strip()) == 0:
        raise HTTPException(status_code=400, detail="Text cannot be empty.")
    if len(body.text.split()) < 20:
        raise HTTPException(status_code=400, detail="Text too short. Provide at least 20 words.")
    result = score(body.text)
    return result


@app.get("/health")
def health():
    return {"status": "ok"}