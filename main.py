import uvicorn
from fastapi import FastAPI
from app.interfaces.api.routes import router as financial_router

app = FastAPI(
    title="AI Financial System API",
    description="Hexagonal Architecture driven AI project with Google Gemini",
    version="1.0"
)

app.include_router(financial_router, prefix="/api/v1")

@app.get("/")
def read_root():
    return {"status": "ok", "message": "AI Financial System API is running"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
