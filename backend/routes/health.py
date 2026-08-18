from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
async def statReport():
    return {"status" : "ok", "message": "Status Ok!"}