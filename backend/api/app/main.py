from fastapi import FastAPI, Depends
from pydantic import BaseModel
from typing import Optional
import os, json, time
import httpx, aiokafka, boto3
import redis
from .security import get_current_user

REDIS_URL = os.getenv("REDIS_URL","redis://redis:6379/0")
KAFKA_BROKERS = os.getenv("KAFKA_BROKERS","kafka:9092")
TOPIC_USER = os.getenv("KAFKA_TOPIC_USER","user_activity")
DDB_TABLE = os.getenv("DDB_TABLE","rtmmsmi_metadata")
AWS_REGION = os.getenv("AWS_REGION","us-west-2")
DDB_ENDPOINT_URL = os.getenv("DDB_ENDPOINT_URL")

rds = redis.Redis.from_url(REDIS_URL, decode_responses=True)
ddb = boto3.resource("dynamodb", region_name=AWS_REGION, endpoint_url=DDB_ENDPOINT_URL).Table(DDB_TABLE)

app = FastAPI(title="RTMMSMI API", version="0.2.0")

class Event(BaseModel):
    user_id: str
    content: str
    media_type: str = "text"
    ts: Optional[int] = None

class TextIn(BaseModel):
    text: str

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/api/v1/ingest/event")
async def ingest(evt: Event, user=Depends(get_current_user)):
    rds.incr(f"user:{evt.user_id}:events")
    try:
        ddb.put_item(Item={"pk": f"user#{evt.user_id}", "sk": str(time.time()), "media_type": evt.media_type, "len": len(evt.content)})
    except Exception:
        pass
    try:
        producer = aiokafka.AIOKafkaProducer(bootstrap_servers=KAFKA_BROKERS)
        await producer.start()
        await producer.send_and_wait(TOPIC_USER, json.dumps(evt.model_dump()).encode())
        await producer.stop()
    except Exception:
        pass
    return {"accepted": True}

@app.post("/api/v1/predict/text")
async def predict_text(x: TextIn, user=Depends(get_current_user)):
    async with httpx.AsyncClient(timeout=3.0) as client:
        try:
            r = await client.post("http://model-service:8002/predict/text", json={"text": x.text})
            return r.json()
        except Exception:
            return {"label":"neutral","score":0.5,"latency_ms":5.0}

@app.get("/api/v1/metrics/summary")
def metrics_summary(user=Depends(get_current_user)):
    keys = [k for k in rds.scan_iter(match="user:*:events")]
    total = sum(int(rds.get(k) or 0) for k in keys)
    return {"users_tracked": len(keys), "events_total": total}
