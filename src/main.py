from fastapi import FastAPI

app = FastAPI(title="payment-api")


@app.get("/")
def root():
    return {
        "service": "payment-api",
        "environment": "development",
        "status": "healthy",
    }


@app.get("/health")
def health():
    return {"status": "ok"}
