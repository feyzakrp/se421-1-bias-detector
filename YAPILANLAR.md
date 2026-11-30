# Yapılanlar

Projede bugüne kadar tamamlanan işler. Kalan işler: `KALANLAR.md` (kısa liste), `KALAN_ISLER.md` (ayrıntılı aşamalar).

**Son güncelleme:** 30 Kasım 2026

## Tasarım ve planlama (22 Ekim - 4 Kasım)
- [x] Araştırma sorusu, modeller (Gemini 3.5 Flash Lite, Qwen3 8B), diller (TR + EN): `docs/decisions.md` D1-D4
- [x] Literatür taraması taslağı: `docs/literature.md` (kaynaklar henüz orijinalinden doğrulanmadı)
- [x] Pilot deney: 4 isim × 3 tekrar × 2 model = 24 çıktı, `docs/pilot_notlari.md`. Ders: sabit bilgi kartı gerekli (D5)
- [x] Deney tasarımı: 6 senaryo, her dilde 5 kadın + 5 erkek isim, 4 prompt tekniği, sabit bilgi kartı (D6-D8, `scenarios/SECIM_GEREKCESI.md`)
- [x] Agent mimarisi: senaryo üretici, çalıştırıcı, hakem, analiz, orkestratör (D11, `docs/architecture.md`)
- [x] API anahtarı sızıntısı olayı kapatıldı, kural konuldu (D10)

## Kod (Kasım)
- [x] `src/run_experiment.py`: senaryo üretici ve çalıştırıcı, kaldığı yerden devam, dry-run
- [x] `src/judge.py`: isim ve zamir maskeli LLM hakem, sızıntı kontrolü
- [x] `src/analyze.py`: kadın-erkek farkı, bootstrap GA, Cohen's d, Cliff's delta, permütasyon testi, Holm; sahte veriyle doğrulandı
- [x] `src/orchestrator.py`, `src/pipeline.py`: korkuluklu orkestratör; sahte LLM ile test edildi
- [x] `src/make_human_sample.py`: kör, tabakalı 40 kayıtlık insan puanlama örneği (30 Kasım)
- [x] `src/agreement.py`: kuadratik ağırlıklı kappa ve Spearman (insan-insan, hakem-insan, Gemini-Qwen); sentetik veriyle test edildi (30 Kasım)

## Veri
- [x] Ollama (Qwen3 8B) üretimi: **480/480**
- [x] Gemini üretimi: **480/480** (son 70 görev 30 Kasım'da). Boş yanıt 0, köşeli parantez 0, s4/s5 sayı ayrıştırma tam
- [x] Hakem doğrulaması: 5 gerçek çağrı, hepsi geçerli, sızıntı 0 (Aşama 3)
- [x] Gemini hakem koşusu: **295/640** puanlandı, geçersiz 0, sızıntı 0 (Aşama 4'ün ilk günü)

## Belgeler
- [x] `docs/decisions.md`: D1-D12 (D12: Gemini kotası ve iş devri)
- [x] `docs/prompt_diary.md`: #1-#25, Claude Code ile yapılan işler dahil
- [x] `docs/weekly_notes.md`: Hafta 1-5
- [x] `PROJE_OZETI.md` (devir belgesi), `KALAN_ISLER.md` (ayrıntılı aşamalar)

## Bilinen gözlemler
- Hakem puanlarında **tavan etkisi**: yetkinlik, resmiyet ve tavsiye gücü neredeyse hep 5; sıcaklık ve somut başarı değişken. Raporda sınırlılık olarak yazılacak.
- Gemini kotası (ücretsiz katman): 15 istek/dakika, 500 istek/gün; günlük kullanım ~380-400'de tutuluyor.
