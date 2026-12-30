"""Eğitilmiş modelle (TF-IDF + Logistic Regression) duygu tahmini."""
import re
from pathlib import Path

from utils import turkish_lower

MODEL_PATH = Path(__file__).with_name("model") / "textmood.joblib"


def normalize(text):
    """Küçük harfe çevirir, noktalama ve rakamları atar.

    Nötr örnekler Vikipedi'den geldiği için bunlar bırakılırsa model duyguyu değil
    yazım biçimini öğrenir.
    """
    return " ".join(re.findall(r"[^\W\d_]+", turkish_lower(text)))


def load_model(path=MODEL_PATH):
    """Model dosyası veya scikit-learn yoksa None döndürür; program kurallarla çalışır."""
    try:
        import joblib

        return joblib.load(path)
    except (ImportError, FileNotFoundError):
        return None


def predict_mood(model, text):
    """(duygu, olasılık) döndürür, ör. ("Negatif", 0.93)."""
    if not normalize(text):
        return "Nötr", 1.0
    probabilities = model.predict_proba([text])[0]
    best = probabilities.argmax()
    return str(model.classes_[best]), float(probabilities[best])
