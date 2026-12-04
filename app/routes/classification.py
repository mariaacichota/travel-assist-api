from fastapi import APIRouter, Depends, HTTPException
from app.core.security import get_current_user
from app.schemas.classification import ClassificationRequest, ClassificationResponse
from app.services.classifier import classify_text

router = APIRouter(tags=['Classification'])

@router.post('/classify', response_model=ClassificationResponse, responses={401: {'description': 'Autenticação obrigatória'}, 503: {'description': 'Modelo indisponível'}})
def classify(body: ClassificationRequest, user=Depends(get_current_user)):
    """Classifica a intenção de uma mensagem em inglês."""
    try:
        return classify_text(body.text)
    except FileNotFoundError:
        raise HTTPException(status_code=503, detail='Modelo ainda não treinado')
