from fastapi import FastAPI
from config import settings
from api.v1.endpoints import router as v1_router

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG,
)

# Include routers
app.include_router(v1_router)

@app.get("/")
async def root():
    return {"message": "Welcome to FastAPI + Gunicorn + Uvicorn Template!"}

# Optional: For Gunicorn to find the app
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.RELOAD,
        workers=1 if settings.RELOAD else settings.MAX_WORKERS,
    )