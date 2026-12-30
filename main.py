import random

from ml_model import load_model, predict_mood
from utils import analyze_mood

def load_examples(file_path="examples.txt"):
    """examples.txt dosyasındaki cümleleri yükler"""
    examples = []
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#"):  # yorum satırlarını atla
                    examples.append(line)
    except FileNotFoundError:
        print("⚠️ examples.txt bulunamadı, sadece manuel girdi kullanılacak.")
    return examples

def show_result(sentence, model):
    """İki yöntemin sonucunu yan yana yazdırır."""
    print("Kurallar:", analyze_mood(sentence))
    if model is not None:
        mood, probability = predict_mood(model, sentence)
        print(f"Model:    {mood} (%{probability * 100:.0f} emin)")

# Örnekleri ve modeli yükle
examples = load_examples()
model = load_model()

print("📊 TextMood: Türkçe Duygu Analizi")
if model is None:
    print("ℹ️ Model kullanılamıyor, yalnızca kurallar çalışacak. Model için: pip install -r requirements-ml.txt")

while True:
    print("\nSeçenekler:")
    print("1: Manuel cümle gir")
    print("2: examples.txt içinden rastgele cümle test et")
    print("q: Çıkış")

    choice = input("Seçiminiz: ").strip().lower()

    if choice == "q":
        break
    elif choice == "1":
        sentence = input("Cümle yazın: ")
        show_result(sentence, model)
    elif choice == "2":
        if examples:
            sentence = random.choice(examples)
            print("Örnek cümle:", sentence)
            show_result(sentence, model)
        else:
            print("⚠️ examples.txt boş veya bulunamadı.")
    else:
        print("⚠️ Geçersiz seçenek, lütfen tekrar deneyin.")