# 😊 TextMood: Türkçe Duygu Analizi

Türkçe cümleleri **pozitif, negatif veya nötr** olarak sınıflandıran, sözlük tabanlı bir duygu analizi aracı. Komut satırından çalışır. İstenirse hazır örnek cümleler üzerinde test yapılabilir.

![Ekran görüntüsü](screenshot.png)

## ✨ Özellikler

- **Sözlük tabanlı skorlama:** Cümledeki olumlu ve olumsuz kelimeler sayılarak duygu skoru hesaplanır.
- **Olumsuzluğu anlar:** "Mutlu değilim", "sevmedim" ve "mutlu hissetmiyorum" negatif; "mutsuz değilim" pozitif sayılır.
- **Türkçe harfler:** Büyük I/İ harfleri doğru küçültülür ("İYİYİM" → "iyiyim").
- **İki kullanım modu:** Elle cümle girme veya `examples.txt` dosyasından rastgele örnek test etme
- **Emoji ve kısa yorum** ile okunabilir çıktı
- Ek kütüphane gerektirmez (yalnızca standart Python)

## 🚀 Çalıştırma

```bash
git clone https://github.com/merweplt/TextMood.git
cd TextMood
python main.py
```

Örnek oturum:

```
Seçiminiz: 1
Cümle yazın: Bugün çok mutluyum!
Pozitif 😊 - Harika hissediyorsun!

Seçiminiz: 1
Cümle yazın: Üzgün hissediyorum
Negatif 😞 - Moralin bozuk gibi...

Seçiminiz: 1
Cümle yazın: Mutlu değilim
Negatif 😞 - Moralin bozuk gibi...
```

Testleri çalıştırmak için:

```bash
python -m unittest
```

## 📁 Proje Yapısı

```
TextMood/
├── main.py         # Menü ve kullanıcı etkileşimi
├── utils.py        # analyze_mood(): sözlük ve olumsuzluk kuralları
├── test_utils.py   # Testler
└── examples.txt    # Test için örnek cümleler
```

## 📌 Geliştirme Planı

Bu proje, duygu analizinin temel mantığını kural tabanlı bir yaklaşımla gösterir. Sonraki adımlar:

- [x] Kelime listelerini genişletmek ve olumsuzluk eklerini ("mutlu değilim") ele almak
- [ ] "Ne mutlu ne üzgün" gibi kalıpları ve kinayeyi ele almak
- [ ] Etiketli bir Türkçe veri setiyle makine öğrenmesi modeli (TF-IDF + Logistic Regression) eğitip kural tabanlı yöntemle karşılaştırmak
