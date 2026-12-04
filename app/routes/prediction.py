from fastapi import APIRouter, Depends
from app.core.security import get_current_user
from app.schemas.prediction import PredictionRequest, PredictionResponse
from app.models.user import User
router = APIRouter(tags=["Prediction"])

@router.post("/predict", response_model=PredictionResponse, summary="Receber mensagem para classificação", responses={401:{"description":"Token ausente ou inválido"}})
def predict(request: PredictionRequest, current_user: User = Depends(get_current_user)):
    return PredictionResponse(message=request.message, status="model_not_implemented")
