# 😊 TextMood: Türkçe Duygu Analizi

Türkçe cümleleri **pozitif, negatif veya nötr** olarak sınıflandıran, sözlük tabanlı bir duygu analizi aracı. Komut satırından çalışır. İstenirse hazır örnek cümleler üzerinde test yapılabilir.

![Ekran görüntüsü](screenshot.png)

## ✨ Özellikler

- **Sözlük tabanlı skorlama:** Cümledeki olumlu ve olumsuz kelimeler sayılarak duygu skoru hesaplanır.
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
```

## 📁 Proje Yapısı

```
TextMood/
├── main.py         # Menü ve kullanıcı etkileşimi
├── utils.py        # analyze_mood(): sözlük tabanlı skorlama
└── examples.txt    # Test için örnek cümleler
```

## 📌 Geliştirme Planı

Bu proje, duygu analizinin temel mantığını kural tabanlı bir yaklaşımla gösterir. Sonraki adımlar:

- [ ] Kelime listelerini genişletmek ve olumsuzluk eklerini ("mutlu değilim") ele almak
- [ ] Etiketli bir Türkçe veri setiyle makine öğrenmesi modeli (TF-IDF + Logistic Regression) eğitip kural tabanlı yöntemle karşılaştırmak
