# 😊 TextMood: Türkçe Duygu Analizi

Türkçe cümleleri **pozitif, negatif veya nötr** olarak sınıflandıran, bir duygu analizi aracı. İki yöntemi yan yana gösterir: elle yazılmış **kurallar** ve yaklaşık 436 bin cümleyle eğitilmiş bir **makine öğrenmesi modeli**. Tarayıcıdan veya komut satırından çalışır. İstenirse hazır örnek cümleler üzerinde test yapılabilir.

![Web ekranı: iki yöntemin sonucu yan yana](web-screenshot.jpg)

## ✨ Özellikler

- **Sözlük tabanlı skorlama:** Cümledeki olumlu ve olumsuz kelimeler sayılarak duygu skoru hesaplanır.
- **Olumsuzluğu anlar:** "Mutlu değilim", "sevmedim" ve "mutlu hissetmiyorum" negatif; "mutsuz değilim" pozitif sayılır.
- **Türkçe harfler:** Büyük I/İ harfleri doğru küçültülür ("İYİYİM" → "iyiyim").
- **Web ekranı:** Cümleyi yazınca iki yöntemin sonucu yan yana görünür; telefon boyutuna ve koyu temaya uyar
- **Komut satırı:** Elle cümle girme veya `examples.txt` dosyasından rastgele örnek test etme
- **Emoji ve kısa yorum** ile okunabilir çıktı
- **Makine öğrenmesi modeli:** TF-IDF (kelime ve harf grupları) + Logistic Regression, tahminin olasılığıyla birlikte
- Kurallar ek kütüphane gerektirmez; model için scikit-learn gerekir

## 🚀 Çalıştırma

```bash
git clone https://github.com/merweplt/TextMood.git
cd TextMood
python web.py     # tarayıcıda http://localhost:8080
python main.py    # komut satırı sürümü
```

Web ekranı ek kütüphane gerektirmez ve yalnızca kendi bilgisayarınızdan açılır. 8080 doluysa başka bir numara verin: `python web.py 9000`

Model tahminini de görmek için (Python 3.11 veya üstü):

```bash
pip install -r requirements-ml.txt
python web.py
```

Komut satırında örnek oturum:

```
Seçiminiz: 1
Cümle yazın: Kargo geç geldi, ürün de kırık çıktı
Kurallar: Nötr 😐 - Normal bir gün
Model:    Negatif (%97 emin)

Seçiminiz: 1
Cümle yazın: Mutlu değilim
Kurallar: Negatif 😞 - Moralin bozuk gibi...
Model:    Pozitif (%57 emin)
```

Testleri çalıştırmak için:

```bash
python -m unittest
```

## 📁 Proje Yapısı

```
TextMood/
├── web.py          # Web sunucusu
├── index.html      # Web ekranı
├── main.py         # Komut satırı menüsü
├── utils.py        # analyze_mood(): sözlük ve olumsuzluk kuralları
├── ml_model.py     # Eğitilmiş modeli yükler ve tahmin yapar
├── train_model.py  # Eğitim ve karşılaştırma
├── model/          # Eğitilmiş model ve ölçüm sonuçları
├── test_*.py       # Testler
└── examples.txt    # Test için örnek cümleler
```

## 📊 Karşılaştırma

Eğitimde kullanılmayan 48.839 cümlede sonuçlar ([`model/metrics.json`](model/metrics.json)):

| Ölçüm | Kurallar | Model |
|---|---|---|
| Doğruluk | %63,5 | **%94,1** |
| Macro F1 | 0,557 | **0,911** |
| Film ve otel yorumları (HUMIR) | %49,9 | **%89,1** |
| Ürün yorumları | %46,1 | **%93,3** |
| Mağaza yorumları | %36,3 | **%89,1** |
| Tweetler | %6,7 | **%68,0** |

**Sonuçları okurken:**
- Nötr cümlelerin neredeyse tamamı Vikipedi'den geliyor ve ayırt etmesi kolay. Bu, genel doğruluğu yükseltir; yorum ve tweet satırları daha gerçekçi bir ölçüdür.
- Model yorumlardan öğrendiği için kısa günlük cümlelerde zayıftır. Kurallar için yazılan 20 test cümlesinin yalnızca 11'ini bildi; "Mutlu değilim" ve "Üzgün hissediyorum" cümlelerinde yanıldı. Bu yüzden program iki sonucu da gösterir.

### Modeli yeniden eğitmek

[Turkish Sentiment Dataset](https://huggingface.co/datasets/winvoker/turkish-sentiment-analysis-dataset) (winvoker, CC BY-SA 4.0) sayfasından `train.csv` ve `test.csv` dosyalarını `data/` klasörüne indirin. Veri depoya eklenmemiştir. Eğitim birkaç dakika sürer.

```bash
python train_model.py data/
```

## 📌 Geliştirme Planı

- [x] Kelime listelerini genişletmek ve olumsuzluk eklerini ("mutlu değilim") ele almak
- [x] Web ekranı
- [ ] "Ne mutlu ne üzgün" gibi kalıpları ve kinayeyi ele almak
- [x] Etiketli bir Türkçe veri setiyle makine öğrenmesi modeli (TF-IDF + Logistic Regression) eğitip kural tabanlı yöntemle karşılaştırmak
