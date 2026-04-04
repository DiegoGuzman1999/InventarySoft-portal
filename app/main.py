from fastapi import FastAPI

app = FastAPI(title="sales-service")

@app.get("/health")
def health():
    return {"service": "sales-service", "status": "ok"}