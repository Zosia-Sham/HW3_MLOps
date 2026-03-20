from prometheus_fastapi_instrumentator import Instrumentator
from prometheus_client import Histogram
from fastapi import FastAPI
from fastapi import HTTPException
from pydantic import BaseModel
import random
import time
import string
from app.utils import generate_random_number

inference_time = Histogram(
    "model_inference_seconds",
    "Time spent on model inference"
)

app = FastAPI(
    title="Homework Boilerplate Service",
    description="Simple FastAPI service with empty/demo endpoints",
    version="1.0.0"
)


# -----------------------------
# Root / Healthcheck
# -------------------------
@app.get("/")
def root():
    return {"message": "Service is running"}


@app.get("/health")
def health_check():
    return {"status": "OK"}


# -----------------------------
# Random Number Endpoints
# -------------------------
@app.get("/random/number")
def get_random_number(seed: int | None = None):
    """Return a random integer between 0 and 100 with optional seed"""
    if seed is not None:
        random.seed(seed)
    return {"number": random.randint(0, 100)}


@app.get("/random/number/{min_value}/{max_value}")
def get_random_number_range(min_value: int, max_value: int, seed: int | None = None):
    """Return a random integer within a custom range with optional seed"""
    if seed is not None:
        random.seed(seed)
    return {"number": random.randint(min_value, max_value)}


# -------------------------
# Random Text Endpoints
# -------------------------
@app.get("/random/text")
def get_random_text():
    """Return a random string of fixed length"""
    letters = string.ascii_letters
    text = ''.join(random.choice(letters) for _ in range(10))
    return {"text": text}


@app.get("/random/text/{length}")
def get_random_text_length(length: int):
    """Return a random string with custom length"""
    letters = string.ascii_letters + string.digits
    text = ''.join(random.choice(letters) for _ in range(length))
    return {"text": text}


# -------------------------
# New Batch Endpoint
# -------------------------
@app.get("/random/number/batch")
def get_random_number_batch(
    min_value: int,
    max_value: int,
    count: int,
    seed: int | None = None
):
    """Return a batch of random numbers within a range with optional seed"""
    if seed is not None:
        random.seed(seed)
    # Validate min <= max and count > 0
    if max_value < min_value:
        raise HTTPException(status_code=400, detail="min_value must be <= max_value")
    if count <= 0:
        raise HTTPException(status_code=400, detail="count must be > 0")
    numbers = [generate_random_number(min_value, max_value, seed) for _ in range(count)]
    return {"numbers": numbers}


# -------------------------
# Example POST Endpoint
# -------------------------
class DummyInput(BaseModel):
    name: str
    value: int


@app.post("/dummy")
def dummy_endpoint(data: DummyInput):
    """Echo endpoint - returns whatever was sent"""
    return {
        "received_name": data.name,
        "received_value": data.value,
        "note": "You can replace this logic later"
    }

# -------------------------
# Fake Inference Endpoint
# -------------------------
@app.post("/predict")
def predict():
    # simulate model work
    with inference_time.time():
        sleep_time = random.uniform(0.05, 0.6)
        time.sleep(sleep_time)
        # simulates heavy ML computation - for CPU-bound work
        [x**2 for x in range(10000)]
    return {
        "prediction": random.choice([0, 1]),
        "latency": sleep_time
    }

# -------------------------
# Run locally
# -------------------------
# Command to run:
# uvicorn main:app --reload
Instrumentator().instrument(app).expose(app)
