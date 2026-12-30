import unittest
from pathlib import Path

from ml_model import load_model, normalize, predict_mood

model = load_model()


class NormalizeTest(unittest.TestCase):
    def test_removes_case_punctuation_and_digits(self):
        self.assertEqual(normalize("ÇOK İyi, 10/10 ILIK!"), "çok iyi ılık")

    def test_missing_model_file_returns_none(self):
        self.assertIsNone(load_model(Path("yok.joblib")))


@unittest.skipIf(model is None, "requirements-ml.txt kurulu değil")
class PredictMoodTest(unittest.TestCase):
    def test_clear_reviews(self):
        for text, mood in {
            "Ürün çok kaliteli, herkese tavsiye ederim": "Pozitif",
            "Berbat bir ürün, iki günde bozuldu, iade ettim": "Negatif",
            "Ankara, Türkiye'nin başkentidir.": "Nötr",
        }.items():
            with self.subTest(text):
                self.assertEqual(predict_mood(model, text)[0], mood)

    def test_text_without_words_is_neutral(self):
        self.assertEqual(predict_mood(model, "123 !!"), ("Nötr", 1.0))


if __name__ == "__main__":
    unittest.main()
