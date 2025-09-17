from fastapi import APIRouter

router = APIRouter(prefix="/v1", tags=["v1"])

@router.get("/health")
async def health_check():
    return {"status": "OK", "message": "Service is healthy"}

@router.get("/hello")
async def hello(name: str = "World"):
    return {"message": f"Hello, {name}!"}