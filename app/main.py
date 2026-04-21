from fastapi import FastAPI
from app.api.webhooks import router as webhook_router

app = FastAPI(title="GitHub AI PR Reviewer")

@app.get("/")
async def health_check():
    return {"status": "ok", "message": "GitHub AI PR Reviewer is running"}

app.include_router(webhook_router, prefix="/api/webhooks", tags=["webhooks"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
