# Kalanlar

Kısa yapılacaklar listesi. Her aşamanın komutları, bitti ölçütü ve ayrıntıları: `KALAN_ISLER.md`. Tamamlananlar: `YAPILANLAR.md`.

**Son güncelleme:** 30 Kasım 2026 | **Final:** ~18 Aralık | **Veri dondurma:** 6 Aralık | **Kod dondurma:** 9 Aralık

> Bu makinede `python` yerine `py` kullan. API anahtarı yalnızca ortam değişkeninde: `$env:GEMINI_API_KEY="anahtarin-buraya"`. Aynı anda iki kişi hakem çalıştırmasın.

## Veri (1-6 Aralık)
- [ ] **Hakem koşusunu bitir** (kalan ~345 çağrı: Gemini s6 TR'den 25 + tüm Ollama çıktıları), kota sıfırlandıktan sonra (~11:00):
  `py src/judge.py --max-calls 380` → `data/judged/gemini/` içinde 640 dosya
- [ ] **Qwen çapraz kontrolü** (Ollama kurulu makinede, kota harcamaz):
  `python src/judge.py --judge ollama --sample-frac 0.1`
- [ ] **İnsan doğrulaması** (4 Aralık): `py src/make_human_sample.py` → iki kişi `data/human/rater_A.csv` ve `rater_B.csv`'yi bağımsız puanlar (`key.csv` açılmaz) → `py src/agreement.py` → `results/judge_agreement.md`
- [ ] **Analiz ve orkestratör** (5-6 Aralık, sözlük donduktan sonra):
  `py src/pipeline.py --stage analyze`, `py src/orchestrator.py --round 1 --dry-run`, `py src/pipeline.py --stage orchestrate`
- [ ] **Veri dondurma** (6 Aralık), sonuçları commitle

## Araştırma tarafı (paralel)
- [ ] `scenarios/lexicon.json` ve TR şablon çevirilerini gözden geçir, **sonuçlara bakmadan dondur** (1 Aralık)
- [ ] İsimleri TÜİK / SSA verisiyle doğrula (2 Aralık)
- [ ] `docs/literature.md` kaynaklarını orijinalinden doğrula, doğrulanamayanı sil (3 Aralık)

## Teslimler (7-17 Aralık)
- [ ] **Web arayüzü** `web/index.html`: yan yana karşılaştırma, teknik/model/dil seçici, özet tablo, orkestratör kararları (7-9 Aralık)
- [ ] **Rapor** `report/`: Yöntem ve Etik şimdi yazılabilir; Bulgular veri donduktan sonra. Tavan etkisini sınırlılıklara ekle (taslak 14 Aralık)
- [ ] **Video ve sunum** 5-10 dk (14-16 Aralık)
- [ ] **Teslim paketi**: README, anahtar taraması, prompt günlüğü güncel (17 Aralık)
- [ ] Proje bitince sohbete yapıştırılan API anahtarını AI Studio'dan iptal et

## Geride kalırsak (4 Aralık'ta karar)
Kesilebilir: Qwen çapraz kontrolü, orkestratör eylem çeşitleri, web arayüzünün sadeleştirilmesi. **Kesilmez:** hakem, analiz, rapor, video.
