from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
import time

app = FastAPI(title="Model Service", version="0.1.1")

class TextIn(BaseModel):
    text: str

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/predict/text")
def predict_text(x: TextIn):
    t0 = time.time()
    ps = ["good","great","love","awesome","excellent","🔥","👍"]
    ns = ["bad","hate","awful","terrible","worst"]
    txt = x.text.lower()
    score = 0.5 + 0.1*sum(w in txt for w in ps) - 0.1*sum(w in txt for w in ns)
    score = min(max(score,0.01),0.99)
    label = "positive" if score >= 0.55 else ("negative" if score <= 0.45 else "neutral")
    return {"label": label, "score": round(score,3), "latency_ms": round((time.time()-t0)*1000,2)}

@app.post("/predict/image")
async def predict_image(file: UploadFile = File(...)):
    return {"objects":[{"label":"person","score":0.92},{"label":"phone","score":0.77}]}

@app.post("/transcribe")
async def transcribe(file: UploadFile = File(...)):
    return {"text":"This is a mocked transcription of your audio."}
