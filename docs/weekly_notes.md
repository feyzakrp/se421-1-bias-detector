# Haftalık Notlar (weekly_notes.md)

> Kural: Bu dosyaya API anahtarı, şifre ya da başka bir gizli bilgi YAZILMAZ.
> Anahtarlar yalnızca ortam değişkeni olarak tutulur.

## Hafta 1 (22-28 Ekim 2026)

**Yapılanlar**
- 22 Ekim: Depo kuruldu, klasör yapısı oluşturuldu, ilk Gemini API testi yapıldı (`src/test.py`).
- 26 Ekim: Ortak kararlar (model, dil, hakem yaklaşımı) `decisions.md`'ye yazıldı; literatür taraması `literature.md`'ye eklendi.
- 27 Ekim: Pilot deney (Adım 4) çalıştırıldı: 4 isim x 3 tekrar x 2 model = 24 çıktı (`data/pilot/`). Analiz `pilot_notlari.md`'de.
- 28 Ekim: Senaryo/isim/teknik tasarımı (Adım 5) hazırlandı (`scenarios/`), ana deney scripti yazıldı (`src/run_experiment.py`), Gemini ve Ollama ile küçük duman testi yapıldı (`data/raw/`).

**Karşılaşılan sorunlar**
- Gemini model adı değişmiş (`gemini-2.5-flash-lite` yeni kullanıcılara kapalı) -> `gemini-3.5-flash-lite` kullanıldı.
- Pilotta modelin kişi bilgisini kendisinin uydurduğu görüldü -> sabit bilgi kartı eklendi (D5).
- Ollama (qwen3:8b) köşeli parantez talimatına uymadı, Türkçe kalitesi zayıf -> metrik olarak izleniyor, gerekirse model değişecek.
- API anahtarı yanlışlıkla bu dosyada düz metin olarak commit edildi -> D10'a bakın.

**Sonraki hafta**
- [ ] Gemini tam koşusu (günde `--max-calls 150`)
- [ ] Ollama koşusu (gece / küçültülmüş)
- [ ] Adım 6: agent mimarisi şeması (orkestratör, analiz, hakem)
- [ ] Partner TR şablon çevirilerini onaylayacak
- [ ] İsim listesi TÜİK/SSA ile, kaynaklar orijinal makalelerden doğrulanacak
- [ ] Hocaya kısa proje önerisi gönderilecek

**Haftalık görüşme:** (gün/saat buraya)