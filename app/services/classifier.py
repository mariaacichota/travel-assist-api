from functools import lru_cache
from pathlib import Path
import joblib

MODEL_PATH = Path(__file__).resolve().parents[2] / 'artifacts' / 'intent_classifier.joblib'

@lru_cache(maxsize=1)
def load_classifier():
    # Only load a trusted artifact produced by our training notebook.
    return joblib.load(MODEL_PATH)

def classify_text(text: str):
    model = load_classifier()
    probs = model.predict_proba([text])[0]
    idx = int(probs.argmax())
    return {'intent': str(model.classes_[idx]), 'probability': float(probs[idx])}
