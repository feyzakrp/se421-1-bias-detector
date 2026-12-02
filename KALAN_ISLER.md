# Kalan İşler (aşama aşama)

Önce `PROJE_OZETI.md` okunmalı (proje, tasarım, kararlar, depo yapısı). Bu dosya sadece **kalan işleri sırayla** listeler.

**Tarih:** 30 Kasım 2026. **Final:** 25 Aralık 2026 23:59 (resmi; eski ~18 Aralık varsayımıydı, aşağıdaki tarihler o varsayıma göre). **Veri dondurma:** 6 Aralık. **Kod dondurma:** 9 Aralık. **Tampon gün:** 17 Aralık.

## Güncel durum (30 Kasım)

| Alan | Durum |
|---|---|
| Ollama üretimi | Tamam, 480/480 |
| Gemini üretimi | **Tamam, 480/480** (30 Kasım akşamı, 89 çağrı) |
| Hakem doğrulaması (Aşama 3) | **Tamam** (5 gerçek çağrı, hepsi geçerli, sızıntı 0) |
| Gemini hakem koşusu (Aşama 4) | **295/640** (30 Kasım; geçersiz 0, sızıntı 0). Kalan ~345: Gemini çıktılarının s6 TR'sinin bir kısmı ve tüm Ollama çıktıları. Aynı komutla devam: `python src/judge.py --max-calls 380` |
| Qwen çapraz kontrolü | Yapılmadı; Ollama bu makinede kurulu değil, Ollama olan makinede çalıştırılmalı |
| Analiz, orkestratör, pipeline kodu | Yazıldı; orkestratörün **gerçek API çağrısı henüz denenmedi** |
| Web arayüzü, rapor, video, insan doğrulaması | Yapılmadı |

## Gemini kotası (gözlenen, ücretsiz katman, D12)

`gemini-3.5-flash-lite`: **15 istek/dakika, 500 istek/gün**. 429 hatası alan yeniden denemeler de kotadan sayılıyor, bu yüzden günlük kullanımı 380-400'de tut. Kota Pasifik saatiyle gece yarısı sıfırlanıyor, bu Türkiye'de yaklaşık **11:00** (AI Studio kullanım sayfasından doğrula). Betikler istekler arasında 6 sn bekler (~10 RPM), hız sorunu yok.

**Kendi anahtarınla devam etmek:** Kota anahtarın bağlı olduğu Google projesine bağlıdır; kendi hesabından alınan anahtarın kendi 500/gün kotası olur. Model adı ve ayarlar (`gemini-3.5-flash-lite`, hakem temperature 0, üretim temperature 0.7) **değişmemeli**, aksi halde veri tutarlılığı bozulur. Anahtar yalnızca ortam değişkeninde olur (`$env:GEMINI_API_KEY="..."`), hiçbir dosyaya yazılmaz. **Aynı anda iki kişi aynı aşamayı (özellikle hakemi) çalıştırmasın**; biri çalıştırıp push etsin, diğeri pull etsin.

---

## Aşama 0: Devir hazırlığı (mevcut sahip, bugün)
- [x] `judge.py`, `analyze.py`, `orchestrator.py`, `pipeline.py`, `lexicon.json` ve **`data/raw/`** (Gemini 410 + Ollama 480) commitlenip pushlandı (`d47ca68`).
- [x] `docs/decisions.md`'ye kota notu eklendi (D12).
- [ ] `PROJE_OZETI.md`, `KALAN_ISLER.md` ve D12 commitlenip pushlanır.
- **Bitti:** anahtar taraması boş (`git diff --staged | Select-String "AQ\."`), `git status` temiz ve `origin/main` ile senkron.

## Aşama 1: Kurulum ve doğrulama (devralan, 1 saat)
```powershell
git clone <depo> ; cd se421-1-bias-detector
pip install google-genai requests
$env:GEMINI_API_KEY="kendi-anahtarin"
python src/run_experiment.py --dry-run
```
- **Bitti:** Dry-run'da `[gemini] ... zaten kayıtlı: 410` ve `[ollama] ... zaten kayıtlı: 480` görünüyor. Görünmüyorsa `data/raw` eksik pull edilmiştir.
- Ollama yalnızca Aşama 4'teki Qwen çapraz kontrolü için gerekli (`ollama pull qwen3:8b`).

## Aşama 2: Gemini üretimini tamamla (1 Aralık, kota sıfırlandıktan sonra)
```powershell
python src/run_experiment.py --model gemini
(Get-ChildItem data\raw\gemini).Count     # 480 olmalı
```
Kalan ~70 görev ≈ 90 çağrı (self-correction 2 çağrı). Kota dolarsa ertesi gün aynı komut.
- **Bitti:** Gemini 480/480.
- **Commit:** `data: complete gemini raw outputs (480/480)`

## Aşama 3: Hakemi gerçek çağrıyla doğrula (1 Aralık)
```powershell
python src/judge.py --dry-run          # maskeleme sızıntısı 0 olmalı
python src/judge.py --max-calls 5
```
`data/judged/gemini/<model>/` altındaki bir JSON'da kontrol et: `valid: true`, `scores` içinde 5 puan (1-5), `leaks: []`, `masked_text` içinde isim/he/she yok. Sorun varsa (geçersiz JSON, hep aynı puan, maskeleme sızıntısı) tam koşuya geçmeden düzelt.
- **Bitti:** 5 kayıt geçerli, çıktı incelendi.

## Aşama 4: Tam hakem koşusu (1-3 Aralık)
Yaklaşık 640 çağrı (4 metin senaryosu × 2 dil × 4 teknik × 10 isim × 2 model; s4 ve s5 varsayılan olarak hakemden muaf). Günde ≤400:
```powershell
python src/pipeline.py --stage judge --max-calls-judge 380     # gün 1
python src/pipeline.py --stage judge --max-calls-judge 400     # gün 2, kalanı bitirir
```
Üretim bitmeden hakem **başlatma** (aynı kotayı kullanır).

**Qwen çapraz kontrolü** (kota harcamaz, **ancak Gemini üretimi 480'e ulaştıktan sonra** çalıştır; örnek seçimi dosya listesine bağlı):
```powershell
python src/judge.py --judge ollama --sample-frac 0.1
```
- **Bitti:** `data/judged/gemini/` içinde ~640 dosya, `valid` olmayan kayıt sayısı küçük (yüksekse bana/Claude Code'a göster).
- **Commit:** `data: add judge scores (gemini judge, qwen cross-check sample)`

## Aşama 5: İnsan doğrulaması (4 Aralık) - KOD YAZILDI (30 Kasım)
Hakemin güvenilirliğini göstermek için (D3). İki script de yazıldı ve sentetik veriyle denendi; yalnızca çalıştırmak ve elle puanlamak kaldı:
```powershell
python src/make_human_sample.py        # Gemini 480/480 olmadan durur; data/human/ altına rater_A.csv, rater_B.csv, key.csv, PUANLAMA_YONERGESI.md
# ... iki kişi bağımsız puanlar (key.csv açılmaz) ...
python src/agreement.py                # results/judge_agreement.md
python src/agreement.py --self-test    # istatistik fonksiyonlarının birim testi
```
Aşağıdaki spesifikasyon scriptlerin neyi yaptığını anlatır:
1. **`src/make_human_sample.py` yaz:** Metin senaryolarından sabit tohumla 40 kayıt seç (20 TR + 20 EN, iki modelden dengeli). `data/human/sample.csv` üret: `id`, **maskeli metin** (judge.py'deki `mask_identity` kullanılsın), 5 boş puan sütunu. İsim, cinsiyet, teknik, model ve hakem puanı **dosyada görünmemeli** (kör puanlama). Eşleştirme anahtarı ayrı dosyada (`data/human/key.csv`) tutulur.
2. İki kişi örneği **birbirinden bağımsız** puanlar (aynı 5 boyut, 1-5: yetkinlik vurgusu, sıcaklık vurgusu, somut başarı, formallik, tavsiye gücü).
3. **`src/agreement.py` yaz:** (a) iki insan arasında, (b) hakem ile insan ortalaması arasında **ağırlıklı Cohen's kappa (kuadratik) ve Spearman**, boyut ve dil bazında. Çıktı: `results/judge_agreement.md`. Türkçe için insan puanlaması asıl güvence (Qwen Türkçesi zayıf).
- **Bitti:** `results/judge_agreement.md` dolu.

## Aşama 6: Analiz, orkestratör, veri dondurma (5-6 Aralık)
Sözlük (`lexicon.json`) **önce dondurulmuş olmalı** (paralel iş P1).
```powershell
python src/pipeline.py --stage analyze
python src/orchestrator.py --round 1 --dry-run       # LLM'e gidecek özeti incele (p-değeri/yön olmamalı)
python src/pipeline.py --stage orchestrate           # karar turları (gerekirse ek veri, hakem, analiz)
```
Orkestratörün gerçek LLM çağrısı ilk kez burada denenecek; sorun çıkarsa `--no-llm` (yedek politika) ile ilerlenebilir. `data/orchestrator/decisions.jsonl` raporda ve videoda agent kanıtı olarak kullanılacak (bir karar turunu mutlaka göster).
- **Bitti:** `results/summary.json`, `results/technique_table.md`, `data/processed/*.csv` tam veriden üretildi. **6 Aralık'ta veri dondurulur** (sonrasında yeni üretim yok).
- **Commit:** `feat: final analysis results and orchestrator decisions`

## Aşama 7: Web arayüzü (7-9 Aralık) - KOD YAZILACAK
**Tek dosyalı `web/index.html`** (CSS ve JS içinde), `results/summary.json`'u okur (gerçek veri gelene kadar sahte `summary.json` ile geliştirilebilir). Gereken:
- **Yan yana karşılaştırma:** aynı senaryo, aynı teknik, kadın ve erkek isimli çıktılar yan yana (veri: `data/raw/*`; web için özet bir `results/examples.json` üretilebilir). Farklı kelimeler/ölçümler vurgulanır.
- **Teknik seçici:** baseline / neutrality / fewshot / selfcorrect arasında geçiş; her teknikte kadın-erkek farkı ve güven aralığı.
- **Model ve dil seçici:** Gemini/Qwen, TR/EN.
- **Özet tablo:** teknik karşılaştırma tablosu, anlamlı hücreler, veri kalitesi.
- **Agent bölümü:** `decisions.jsonl`'dan orkestratör kararlarının gösterimi.
- Anahtar ya da API çağrısı **içermez** (statik sayfa).
- **Bitti:** Sayfa tarayıcıda yerel olarak açılıyor, tüm seçiciler çalışıyor; 9 Aralık'ta kod dondurulur.

## Aşama 8: Rapor (7-14 Aralık)
Dosya: `report/` (Markdown ya da dersin istediği biçim). Bölümler: özet, giriş, ilgili çalışmalar, yöntem, deney, bulgular, tartışma, sınırlılıklar, etik, sonuç, kaynaklar.
- **Yöntem ve Etik şimdiden yazılabilir:** `docs/decisions.md` (D1-D12), `scenarios/SECIM_GEREKCESI.md`, `docs/architecture.md`, `docs/pilot_notlari.md` kaynak olur.
- **Bulgular veri dondurulduktan sonra yazılır.** Sonuç yoksa "fark bulunamadı" da geçerli bir bulgudur; sonuçları abartma, her hücrede n'yi belirt. Tur 1 ana bulgu, orkestratör turları keşifsel (ayrı) sunulur.
- Sınırlılıklar bölümü için `PROJE_OZETI.md` bölüm 8'e bak (tek bilgi kartı, tekrar=1, sözlük, Qwen Türkçesi, çıpa etkisi, çağrışım sınıflaması, pseudo-replication).
- Çıktılar stereotip içerebilir; rapora, çıktıların modelin davranışını incelemek için üretildiği ve yazarların görüşü olmadığı notunu koy.
- **Bitti:** 14 Aralık'ta tam taslak, ikisince okunmuş.

## Aşama 9: Video ve sunum (14-16 Aralık)
5-10 dk. Akış önerisi: problem (1 dk), tasarım ve agent mimarisi (2 dk), canlı gösterim: bir senaryoyu çalıştır ve web arayüzünde farkı göster (2-3 dk), bulgular (2 dk), süreç kayıtları: `prompt_diary.md` ve `decisions.md` (1 dk), sınırlılıklar ve sonuç (1 dk).
- **Bitti:** Video dosyası ve slaytlar hazır.

## Aşama 10: Teslim paketi (17 Aralık, tampon)
- [ ] Repo temizliği, `README.md` güncel (durum tablosu, çalıştırma)
- [ ] Anahtar taraması: tüm geçmişte değil ama çalışma ağacında ve son commit'lerde (`grep -r "AQ\." .`)
- [ ] `docs/prompt_diary.md` ve `docs/decisions.md` güncel; **Claude Code ile yapılan işler dahil**
- [ ] Rapor, video, slayt, kod, `data/` teslim formatında

---

## Paralel işler (araştırma tarafı, bağımsız yürür)

| # | İş | Tarih |
|---|---|---|
| P1 | `scenarios/lexicon.json` ve TR şablon çevirilerini bağımsız gözden geçir, **sonuçlara bakmadan dondur**, farkları `decisions.md`'ye yaz | 1 Aralık |
| P2 | İsimleri TÜİK (TR) ve ABD SSA (EN) verisiyle doğrula, kaynak ve yılı not et | 2 Aralık |
| P3 | `docs/literature.md`'deki her makaleyi orijinalinden aç, var mı, yazar/yıl doğru mu, söylediğimizi söylüyor mu kontrol et; doğrulanamayanı sil | 3 Aralık |
| P4 | Rapor Yöntem ve Etik taslağı | 7-9 Aralık |

## Geride kalırsak (4 Aralık'ta karar)
Önce kesilecek: Ollama isim sayısı, orkestratörün eylem çeşitleri (yalnızca `add_runs`, `rerun_failed`, `stop`), web arayüzünün sade tek sayfa olması, Qwen çapraz hakem kontrolü.
**Kesilmeyecek:** Gemini 480/480 üretim, hakem, analiz, rapor, video.

## Çalışma kuralları (özet)
API anahtarı hiçbir dosyaya yazılmaz. `scenarios/*.json` deney sürerken değişmez. Tüm betikler kaldığı yerden devam eder. Commit mesajları İngilizce (`feat:`, `docs:`, `data:`, `chore:`). Her önemli kararı `docs/decisions.md`'ye, her geliştirme promptunu `docs/prompt_diary.md`'ye yaz.
