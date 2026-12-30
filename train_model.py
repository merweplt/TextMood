"""Modeli eğitir ve kural tabanlı yöntemle karşılaştırır.

Kullanım:
    python train_model.py data/

Klasörde veri setinin train.csv ve test.csv dosyaları olmalı (bkz. README).
Çıktılar: model/textmood.joblib ve model/metrics.json
"""
import json
import sys
from pathlib import Path

import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline, make_union

from ml_model import MODEL_PATH, normalize
from utils import analyze_mood

LABELS = {"Positive": "Pozitif", "Negative": "Negatif", "Notr": "Nötr"}
SEED = 42
SELECTION_ROWS = 100_000


def word_features():
    return TfidfVectorizer(preprocessor=normalize, ngram_range=(1, 2), min_df=5, max_features=60_000, sublinear_tf=True)


def char_features():
    # Kelime parçaları Türkçe ekleri yakalar: "sev-me-dim"
    return TfidfVectorizer(preprocessor=normalize, analyzer="char_wb", ngram_range=(3, 5), min_df=10, max_features=60_000, sublinear_tf=True)


CANDIDATES = {
    "word": word_features,
    "word+char": lambda: make_union(word_features(), char_features()),
}


def build(features):
    # Pozitif örnekler çok daha fazla olduğu için sınıflar dengelenir.
    return make_pipeline(CANDIDATES[features](), LogisticRegression(C=2, class_weight="balanced", max_iter=300))


def load(path):
    data = pd.read_csv(path)
    data["label"] = data["label"].map(LABELS)
    data["key"] = data["text"].map(normalize)
    return data[data["key"] != ""].drop_duplicates("key")


def scores(data, predicted):
    result = {
        "accuracy": round(accuracy_score(data["label"], predicted), 3),
        "macro_f1": round(f1_score(data["label"], predicted, average="macro"), 3),
    }
    report = classification_report(data["label"], predicted, output_dict=True, zero_division=0)
    result["recall"] = {label: round(report[label]["recall"], 3) for label in LABELS.values()}
    # Nötr örnekler tek kaynaktan geldiği için pozitif/negatif ayrımı ayrıca, kaynak kaynak ölçülür.
    correct = data["label"] == predicted
    result["accuracy_by_source"] = {
        source: round(float(correct[data["dataset"] == source].mean()), 3) for source in sorted(data["dataset"].unique())
    }
    return result


def main(folder):
    test = load(folder / "test.csv")
    train = load(folder / "train.csv")
    train = train[~train["key"].isin(test["key"])]  # Test cümleleri eğitimde bulunmasın

    # Model seçimi yalnızca eğitim verisiyle yapılır; test verisi en sonda bir kez kullanılır.
    sample = train.sample(min(SELECTION_ROWS, len(train)), random_state=SEED)
    fit, valid = train_test_split(sample, test_size=0.2, random_state=SEED, stratify=sample["label"])
    selection = {}
    for name in CANDIDATES:
        predicted = build(name).fit(fit["text"], fit["label"]).predict(valid["text"])
        selection[name] = round(f1_score(valid["label"], predicted, average="macro"), 3)
        print("doğrulama", name, selection[name], flush=True)
    best = max(selection, key=selection.get)

    model = build(best).fit(train["text"], train["label"])
    metrics = {
        "train_rows": len(train),
        "test_rows": len(test),
        "validation_macro_f1": selection,
        "selected": best,
        "rules": scores(test, test["text"].map(lambda text: analyze_mood(text).split()[0])),
        "model": scores(test, model.predict(test["text"])),
    }
    MODEL_PATH.parent.mkdir(exist_ok=True)
    joblib.dump(model, MODEL_PATH, compress=("xz", 6))
    text = json.dumps(metrics, ensure_ascii=False, indent=2)
    MODEL_PATH.with_name("metrics.json").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
