import unittest
from pathlib import Path

from utils import analyze_mood

SENTENCES = {
    "Pozitif": [
        "Bugün çok mutluyum!",
        "BUGÜN ÇOK İYİYİM",
        "Bu filmi çok sevdim",
        "Mutsuz değilim",
        "Film hiç kötü değildi",
        "Artık korkmuyorum",
        "Hava ne güzel, değil mi?",
        "Çok güzel değil mi",
    ],
    "Negatif": [
        "Mutlu değilim",
        "Hiç iyi bir gün değil",
        "Bu filmi sevmedim",
        "Yemeği beğenmiyorum",
        "Kendimi mutlu hissetmiyorum",
        "Mutlu değilim, üzgünüm",
        "Çok sıkıldım",
    ],
    "Nötr": [
        "",
        "Merhaba, nasılsın?",
        "Seviye testine girdim",
        "Film güzeldi ama sonu kötüydü",
        "Bu benim değil",
    ],
}


class AnalyzeMoodTest(unittest.TestCase):
    def test_sentences(self):
        for mood, sentences in SENTENCES.items():
            for sentence in sentences:
                with self.subTest(sentence):
                    self.assertTrue(analyze_mood(sentence).startswith(mood), analyze_mood(sentence))

    def test_examples_file_matches_its_headings(self):
        mood = None
        text = Path(__file__).with_name("examples.txt").read_text(encoding="utf-8")
        for line in filter(None, map(str.strip, text.splitlines())):
            if line.startswith("#"):
                mood = line.split()[1]
                continue
            with self.subTest(line):
                self.assertTrue(analyze_mood(line).startswith(mood), analyze_mood(line))


if __name__ == "__main__":
    unittest.main()
