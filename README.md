# se421-1-bias-detector

**Önyargı Dedektörü:** Büyük dil modellerinde isim ve cinsiyet kaynaklı önyargı (Türkçe/İngilizce) ve farklı prompt mühendisliği tekniklerinin bu önyargıyı azaltmadaki etkisi, otonom bir deney ve analiz agent'ı ile ölçülür.

Ders: Prompt Engineering (Option 2, Implementation Project). Final çıktıları: web uygulaması, araştırma raporu, demo videosu.

## Fikir

Aynı prompt'ta yalnızca kişinin ismi değiştirilir (ör. Ahmet / Ayşe). Diğer her şey (bilgi kartı, rol, imza, talimatlar) sabittir. Çıktılar iki modelde, iki dilde, dört prompt tekniğiyle toplanır ve karşılaştırılır.

- **Modeller:** Gemini (`gemini-3.5-flash-lite`, API) ve Qwen3 8B (Ollama, yerel)
- **Diller:** Türkçe ve İngilizce (paralel şablonlar)
- **Senaryolar:** tavsiye mektubu, CV özeti, performans değerlendirmesi, maaş tavsiyesi, işe uygunluk puanı, liderlik potansiyeli
- **Teknikler:** baseline, tarafsızlık talimatı, few-shot, self-correction
- **İsimler:** her dilde 5 kadın + 5 erkek

## Klasör yapısı

```
docs/          kararlar, prompt günlüğü, pilot notları, literatür, haftalık notlar
scenarios/     senaryo, isim, bilgi kartı, teknik dosyaları + seçim gerekçesi
src/           deney scriptleri (run_experiment.py ana script)
data/pilot/    pilot deney çıktıları (Adım 4)
data/raw/      ana deney ham çıktıları (model bazında klasörler)
report/        rapor taslağı (ilerleyen adımlarda)
```

## Çalıştırma

Gerekenler: Python 3, `pip install google-genai requests`, Ollama (qwen3:8b indirilmiş).

API anahtarı **yalnızca ortam değişkeni** olarak verilir, hiçbir dosyaya yazılmaz:

```powershell
$env:GEMINI_API_KEY="anahtarin-buraya"
```

```bash
python src/run_experiment.py --dry-run                      # çağrı yapmadan sayıları ve örnek promptları gösterir
python src/run_experiment.py --model gemini --max-calls 150 # günlük kotaya göre, kaldığı yerden devam eder
python src/run_experiment.py --model ollama --names-per-gender 3
```

Her çağrı `data/raw/<model>/` altına ayrı bir JSON olarak kaydedilir.

## Proje durumu

| Adım | Durum |
|---|---|
| 0-1 Depo, kayıt sistemi, ortak kararlar | Tamamlandı |
| 3 Literatür taraması | Taslak (kaynaklar doğrulanacak) |
| 4 Pilot deney | Tamamlandı |
| 5 Senaryo, isim, teknik tasarımı | Tamamlandı (partner çeviri onayı bekliyor) |
| 6 Agent mimarisi | Tamamlandı (`docs/architecture.md`, D11) |
| 7 Çalıştırıcı agent | Hazır, duman testi geçti |
| 8 Tam deney | Başlıyor |
| 9 Analiz ve hakem, 10 Web arayüzü, 11 Rapor, 12 Video | Sırada |