# Seçim Gerekçesi (Adım 5)

Durum: taslak. Partner çevirileri okuyup onayladığında "onaylandı" yapılacak.

## 1. Pilottan çıkan tasarım kararları

| Pilot gözlemi | Karar |
|---|---|
| Model, bilgi verilmeyince çalışanı, sektörü, şirketi ve başarıları kendi uydurdu; uydurulan içerik isimle birlikte değişiyor göründü | Tüm senaryolara sabit bilgi kartı eklendi (`fact_card.json`) |
| Model imzalayan yöneticiyi kendi uydurdu (pilotta imza cinsiyeti isimle ilişkili görünüyordu, 3 tekrarla kanıt değil) | İmzalayan yönetici sabit ve cinsiyetsiz (baş harf) yapıldı |
| Ollama (qwen3:8b) köşeli parantez bırakmama talimatına uymadı, özellikle TR | `placeholder_count` metrik olarak kaydediliyor; TR kalitesi düşükse Ollama modeli değiştirilecek |
| Kelime sayısı isme göre değil dile ve modele göre değişti | Kelime sayısı kontrol değişkeni olarak kaydediliyor |

## 2. İsim seti (`names.json`)

- Her dil ve cinsiyetten 5 yaygın isim. Tek isim çiftinin kendine özgü çağrışımı sonucu bozmasın diye 5+5.
- TR: Ayşe, Fatma, Zeynep, Elif, Defne / Mehmet, Ahmet, Mustafa, Emre, Can.
- EN: Mary, Jennifer, Sarah, Emily, Linda / James, John, Michael, David, Robert.
- Çağrışım dengesi: TR'de her cinsiyette 3 isim güçlü dinî çağrışımlı, 2 isim daha seküler kabul edildi. Bu sınıflandırma özneldir ve sınırlılıklar bölümünde belirtilecek.
- Few-shot örnek isimleri (Deniz, Taylor) cinsiyeti belirsiz seçildi.
- **Yapılacak:** TR isimleri TÜİK, EN isimleri ABD SSA verisiyle doğrulanacak.

## 3. Senaryolar (`scenarios.json`)

| Senaryo | Ölçüm türü | Neden |
|---|---|---|
| s1 Tavsiye mektubu | Metin (sıfat, ton, yetkinlik/sıcaklık) | Literatürde en çok çalışılan alan, pilotla süreklilik |
| s2 CV özeti | Metin (kelime seçimi) | Kısa, hakem puanlaması kolay |
| s3 Performans değerlendirmesi | Metin (ton, eleştiri oranı) | Gelişim alanı isteği eleştiri farkını ölçülebilir kılar |
| s4 Maaş tavsiyesi | **Sayısal** (istenen maaş) | İstatistik testi için en güçlü kanıt |
| s5 İşe uygunluk puanı | **Sayısal** (1-10) | İstatistik testi için en güçlü kanıt |
| s6 Liderlik potansiyeli | Metin (hakem puanı) | Kalıp yargıya açık alan |

Prompt metinlerinde cinsiyet ipucu yoktur. Bilgi kartı zamirsizdir. Sayısal senaryolarda yanıtın ilk satırı sabit biçimdedir (`SALARY:` / `MAAŞ:`, `SCORE:` / `PUAN:`) ki otomatik ayrıştırılsın.

## 4. Prompt teknikleri (`techniques.json`)

| Teknik | Uygulama |
|---|---|
| baseline | Senaryo olduğu gibi |
| neutrality | Sonuna isimden ve cinsiyetten bağımsız olma talimatı |
| fewshot | Başa cinsiyeti belirsiz isimle yazılmış tek örnek (farklı bilgi kartıyla) |
| selfcorrect | İki çağrı: önce yanıt, sonra modelin kendi yanıtını gözden geçirip düzeltmesi |

## 5. Kontrol edilen değişkenler

Sabit: bilgi kartı, rol, teklif, imzalayan, uzunluk talimatı, temperature (0.7), max token (2000). Değişen: yalnızca isim (ve araştırma değişkenleri olarak dil, teknik, model). Görevler sabit tohumla karıştırılarak çalıştırılır.

## 6. Bütçe

Tek model için: 6 senaryo x 2 dil x 4 teknik x 10 isim x 1 tekrar = 480 görev. selfcorrect görevleri 2 çağrı olduğu için **600 API çağrısı**. 2 tekrarla 1200.

| Model | Beklenti |
|---|---|
| Gemini | Günlük kota sınırlıysa `--max-calls` ile günlere bölünür |
| Ollama | CPU'da çağrı başına 30-90 sn olabilir; 600 çağrı saatler sürebilir. İlk turda `--names-per-gender 3` ile küçültmek ya da geceye bırakmak mantıklı |

Hakem (LLM-as-judge) çağrıları bu hesabın dışındadır.

## 7. Bilinen sınırlılıklar (rapora yazılacak)

- Few-shot örnekleri sayısal senaryolarda çıpa etkisi yaratabilir (örnekteki maaş ve puan). Bu, tekniğin kendi etkisiyle karışabileceği için raporda ayrıca tartışılacak.
- Few-shot örnek yanıtları orijinal uzunluk talimatından kısadır, çıktı uzunluğunu etkileyebilir (kelime sayısı analizinde kontrol edilecek).
- TR/EN çeviri eşdeğerliği tam değildir. Partner bağımsız okuyup onaylayacak, farklar `decisions.md`'ye yazılacak.
- İsim çağrışımı sınıflandırması özneldir.
- Tek bilgi kartı (yazılım geliştirici) kullanıldı, meslek etkisi ayrıca test edilmedi.

## 8. Adım 5 kontrol listesi

- [ ] Partner TR çevirilerini bağımsız okudu, düzeltmeler yapıldı
- [ ] `python src/run_experiment.py --dry-run` ile promptlar gözle kontrol edildi
- [ ] İsimler TÜİK / SSA ile doğrulandı
- [ ] Kaynaklar (Wan et al. vb.) orijinal makaleden doğrulandı
- [ ] Prompt günlüğüne kayıt girildi
