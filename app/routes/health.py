from fastapi import APIRouter
router = APIRouter(tags=["Health"])

@router.get("/health")
def health_check():
    return {"status": "ok", "service": "TravelAssist API", "version": "2.0.0"}
