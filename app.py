from fastapi import FastAPI

app = FastAPI(title="Inference Service")


@app.get("/predict")
def predict(x: float) -> dict[str, float]:
    return {"prediction": x * 2}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
