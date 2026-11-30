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

---

## Hafta 2 (29 Ekim - 4 Kasım 2026)

**Yapılanlar**
- 4 Kasım (Furkan, Claude Code): Adım 6 tamamlandı. Beş agent'lı mimari (senaryo üretici, çalıştırıcı, hakem, analiz, orkestratör), Mermaid diyagramı, agent araçları ve dosya sözleşmeleri `docs/architecture.md`'de. Kararlar D11'de: hakem Gemini (isim maskeli, çıktıların %10'u Qwen'e de puanlatılır), orkestratör Gemini, orkestratöre p-değeri verilmez, ek tur ve çağrı sınırları kodla uygulanır.

## Hafta 3-4 (5-26 Kasım 2026)

**Yapılanlar**
- Hocaya midterm proje önerisi maili hazırlandı ve güncel kararlarla (hakem isim maskeli, orkestratör) uyumlu hâle getirildi (son tarih 10 Kasım).
- Mimari (D11) projeyle tutarlılık açısından gözden geçirildi; `decisions.md` ve mailde bulunan çelişkiler listelendi.
- [Bu dönemde yapılan diğer işler ve hocanın geri bildirimi (varsa) buraya eklenecek]

## Hafta 5 (27 Kasım - 3 Aralık 2026)

**Yapılanlar**
- 27 Kasım: Durum tespiti. `data/raw/` içinde yalnızca 16 duman testi kaydı vardı; Adım 8-12 yapılmamıştı. Final ~18 Aralık varsayımıyla plan yapıldı (veri dondurma 6 Aralık, kod dondurma 9 Aralık, tampon 17 Aralık).
- 27-28 Kasım: `src/analyze.py` (kadın-erkek farkı, güven aralığı, permütasyon testi, Holm düzeltmesi, teknik tablosu), `src/judge.py` (isim maskeleme, sızıntı kontrolü, LLM hakem) ve taslak `scenarios/lexicon.json` eklendi; sahte veriyle çevrimdışı test edildi. Gerçek veriyle `analyze.py` çalıştı.
- 28 Kasım: `src/orchestrator.py` ve `src/pipeline.py` eklendi; sahte LLM ve sahte çalıştırıcı ile korkuluklar, yedek politika ve tur sınırı test edildi.
- 27-29 Kasım: Üretim iki pencerede başlatıldı. **Ollama 480/480 tamam**, çıktılarda köşeli parantez yok (sabit bilgi kartı pilot sorununu çözdü).
- 30 Kasım: Gemini 410/480. Günlük kota doldu (AI Studio: 15 RPM, 502/500 RPD).
- 29-30 Kasım: Devir belgeleri yazıldı: `PROJE_OZETI.md` ve `KALAN_ISLER.md` (10 aşamalı plan). Prompt günlüğü ve haftalık notlar güncellendi.

**Karşılaşılan sorunlar**
- `analyze.py` ilk çalıştırmada `lexicon.json` bulunamadı: dosya yanlış klasördeydi, `scenarios/` içine taşındı.
- Gemini günlük kota (500 istek/gün) üretimi durdurdu; 429 yeniden denemeleri de kotadan sayılıyor. Çözüm: üretim ve hakem günlere bölünüyor (günde ≤400 çağrı), kota ~11:00 TR'de sıfırlanıyor.
- `judge.py` ve `orchestrator.py`'nin gerçek Gemini çağrıları henüz denenmedi; ilk kullanımda `--dry-run` ve `--max-calls 5` ile başlanacak.
- `lexicon.json` taslak; partner gözden geçirip sonuçlara bakmadan dondurmalı.

**Sonraki adımlar** (ayrıntı: `KALAN_ISLER.md`)
- [ ] Gemini üretimini 480/480 yap (1 Aralık)
- [ ] Hakemi `--max-calls 5` ile doğrula, sonra tam hakem koşusu (1-3 Aralık)
- [ ] Qwen çapraz hakem kontrolü (Gemini 480'e ulaştıktan sonra)
- [ ] Sözlük ve TR çevirilerini gözden geçir ve dondur (1 Aralık); isim ve literatür doğrulaması (2-3 Aralık)
- [ ] 40 çıktılık insan puanlaması ve uyum hesabı (4 Aralık)
- [ ] Analiz, orkestratör turları, **veri dondurma (6 Aralık)**
- [ ] Web arayüzü (9 Aralık), rapor taslağı (14 Aralık), video (16 Aralık), teslim paketi (17 Aralık)
