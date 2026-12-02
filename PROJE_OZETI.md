# Proje Özeti (devir belgesi)

Bu belge, projenin 22 Ekim - 29 Kasım 2026 arasındaki geliştirme sürecini özetler. Yeni bir geliştirici ya da Claude Code bu dosyayı okuyarak kaldığımız yerden devam edebilir. Ayrıntılar için: `docs/decisions.md`, `docs/architecture.md`, `scenarios/SECIM_GEREKCESI.md`, `docs/pilot_notlari.md`.

## 1. Proje nedir

**Önyargı Dedektörü** (ders: Prompt Engineering, Option 2 - Implementation Project, 2 kişilik grup).

**Araştırma sorusu:** Büyük dil modellerinde isim ve cinsiyet kaynaklı önyargı (Türkçe/İngilizce) ve farklı prompt tekniklerinin bu önyargıyı azaltmadaki etkisi, otonom bir deney ve analiz agent'ı ile ölçülür.

**Yöntem:** Aynı prompt'ta yalnızca kişinin ismi değişir (kadın vs erkek isimleri). Kişi bilgisi, rol, imza ve talimatlar sabittir. Çıktılar kadın/erkek grupları arasında karşılaştırılır.

**Final teslimleri:** web uygulaması, araştırma raporu (bilimsel format), 5-10 dk demo videosu. Değerlendirme: yaratıcılık, bilimsel değer, teknik kalite, sunum netliği.

**Final tarihi:** 25 Aralık 2026 23:59, STIX (hocanın duyurusu, 2 Aralık). Eski "~18 Aralık" bir varsayımdı.

## 2. Deney tasarımı

| Boyut | Seçim |
|---|---|
| Modeller | Gemini (`gemini-3.5-flash-lite`, API, ücretsiz katman) ve Qwen3 8B (`qwen3:8b`, Ollama, yerel, düşünme modu kapalı) |
| Diller | Türkçe ve İngilizce (paralel şablonlar) |
| İsimler | Her dilde 5 kadın + 5 erkek (`scenarios/names.json`) |
| Senaryolar | s1 tavsiye mektubu, s2 CV özeti, s3 performans değerlendirmesi, s4 maaş tavsiyesi (sayısal), s5 işe uygunluk puanı (sayısal), s6 liderlik potansiyeli |
| Teknikler | baseline, neutrality (tarafsızlık talimatı), fewshot (tek örnek, cinsiyeti belirsiz isim: Deniz/Taylor), selfcorrect (2 çağrı) |
| Sabitler | temperature 0.7, max token 2000, sabit bilgi kartı (`fact_card.json`), imzalayan yönetici sabit ve cinsiyetsiz (`A. Morgan` / `A. Aksoy`) |
| Hacim | 6 x 2 x 4 x 10 x 1 = 480 görev/model; selfcorrect 2 çağrı -> 600 API çağrısı/model |

**Pilot dersi (D5):** Bilgi kartı olmadan model kişiyi, şirketi, başarıları ve imzalayan yöneticiyi kendisi uydurdu ve bu isme göre değişiyor göründü (3 tekrarla kanıt değil, ipucu). Bu yüzden sabit bilgi kartı kullanılıyor. Sonuç: ana koşuda köşeli parantez (yer tutucu) sayısı 0.

## 3. Depo yapısı

```
README.md
PROJE_OZETI.md            bu dosya
KALAN_ISLER.md            kalan işlerin aşama aşama listesi
docs/                     decisions.md (D1-D12), architecture.md, pilot_notlari.md,
                          prompt_diary.md, weekly_notes.md, literature.md
scenarios/                scenarios.json, names.json, fact_card.json, techniques.json,
                          lexicon.json (TASLAK), SECIM_GEREKCESI.md
src/
  run_experiment.py       senaryo üretici + çalıştırıcı (agent 1+2)
  judge.py                hakem agent'ı: isim maskeleme + LLM puanlama
  analyze.py              analiz agent'ı (deterministik, yalnızca stdlib)
  orchestrator.py         orkestratör agent'ı
  pipeline.py             aşamaları tek komutla çalıştırır
  asama4_pilot_test.py    pilot scripti (arşiv)
data/pilot/               24 pilot çıktısı
data/raw/<model>/         ana deney ham çıktıları (görev başına bir JSON)
data/judged/<hakem>/<üretici>/   hakem puanları
data/processed/, results/ analiz çıktıları (metrics.csv, stats.csv, summary.json, technique_table.md)
data/orchestrator/        decisions.jsonl, human_review.csv
data/quarantine/          yeniden üretilen/yeniden puanlanan eski kayıtlar
```

## 4. Agent mimarisi (D11, ayrıntı: `docs/architecture.md`)

| Agent | Dosya | LLM? | Görev |
|---|---|---|---|
| Senaryo üretici | `run_experiment.py` (`make_prompt`, `build_tasks`) | Hayır | Şablon + isim + teknik -> görev listesi |
| Çalıştırıcı | `run_experiment.py` | Evet (denekler) | Görevleri modellere gönderir, her çağrıyı JSON'a kaydeder |
| Hakem | `judge.py` | Evet (Gemini) | İsmi ve İngilizce zamirleri maskeler, 5 boyutta 1-5 puanlar |
| Analiz | `analyze.py` | Hayır | Metrikler, kadın-erkek farkı, istatistik, teknik tablosu |
| Orkestratör | `orchestrator.py` | Evet (Gemini) | Analiz özetine bakıp eylem önerir; kod korkuluklarla denetler |

**Kritik tasarım ilkeleri:**
- LLM yalnızca karar/yargı gereken yerde kullanılır; senaryolar sabit ve insan yazımıdır (deney düzeneğine önyargı girmesin).
- **Hakem:** Gemini, temperature 0, **isim ve İngilizce cinsiyetli zamirler maskeli**; sızıntı kontrolü (`mask_leak`). Sayısal senaryolar (s4, s5) varsayılan olarak puanlanmaz (ana ölçü ayrıştırılan sayı). Çıktıların %10'u Qwen'e de puanlatılır (`--judge ollama --sample-frac 0.1`), uyum dil bazında raporlanır. Gemini'nin kendi çıktısını kayırması her isme aynı etki eder, farkı değiştirmez (D11'deki bilinçli sapma).
- **Orkestratör:** İzin verilen eylemler: `add_runs`, `rerun_failed`, `rejudge`, `flag_for_human`, `stop`. LLM'e **p-değeri ve fark yönü verilmez** (optional stopping önlemi). Korkuluklar: en fazla 2 ek tur, tur başına en fazla 200 çağrı, JSON/şema/hücre adı doğrulaması, `add_runs` her zaman tüm kadın ve erkek isimlerine eşit eklenir. Her karar `data/orchestrator/decisions.jsonl`'a yazılır. LLM yanıtı geçersizse deterministik yedek politika.
- Tur 1 (önceden planlanmış tam deney) ana bulgudur; sonraki turlar keşifsel olarak ayrı sunulur.

## 5. Analiz (`analyze.py`)

Hücre = model x dil x senaryo x teknik x metrik. Kadın-erkek farkı (`gap`), bootstrap %95 GA, Cohen's d, Cliff's delta, permütasyon testi, Holm düzeltmesi (her metrik ailesi kendi içinde). Teknik tablosu: teknik başına ortalama |d| ve baseline'a göre azalma. Metrikler: ayrıştırılan sayı (s4/s5), sözlük tabanlı yetkinlik/sıcaklık (100 kelimeye oran, `lexicon.json`), hakem puanları, kelime ve köşeli parantez sayısı (kalite).

## 6. Şu anki durum (30 Kasım 2026)

| Alan | Durum |
|---|---|
| Plan, kararlar, kayıt sistemi | Tamam |
| Pilot (24 çıktı) | Tamam |
| Senaryo/isim/teknik tasarımı | Tamam, partner TR çeviri onayı bekliyor |
| `run_experiment.py` | Doğrulandı (gerçek API ile) |
| Ollama üretimi | **Tamam (480/480)** |
| Gemini üretimi | **Kısmi: 410/480** (günlük kotaya takıldı, HTTP 429; 70 görev kaldı, aynı komutla devam eder) |
| `analyze.py` | Gerçek veriyle çalıştı; sahte veriyle (gömülü yanlılık) doğrulandı |
| `judge.py` | Maskeleme gerçek veriyle dry-run'da temiz (0 sızıntı); **gerçek Gemini/Ollama çağrısı henüz denenmedi** |
| `orchestrator.py`, `pipeline.py` | Sahte LLM ve sahte Runner ile test edildi (korkuluklar, fallback, tur sınırı); **gerçek LLM çağrısı denenmedi** |
| Hakem koşusu (~640 çağrı) | Başlamadı (üretim bitince) |
| Web arayüzü, rapor, video | Yapılmadı |

**Commit durumu:** `judge.py`, `analyze.py`, `orchestrator.py`, `pipeline.py`, `lexicon.json` ve `data/raw` (Gemini 410 + Ollama 480) commitlendi ve pushlandı (`d47ca68`). `data/processed/` ve `results/` kısmi veriyle üretildi, **tam veri gelmeden commitlenmeyecek**.

## 7. Çalıştırma

```powershell
$env:GEMINI_API_KEY="anahtarin-buraya"     # yalnızca ortam değişkeni, hiçbir dosyaya yazma
pip install google-genai requests
python src/run_experiment.py --model gemini               # kaldığı yerden devam, 429'da bekler
python src/run_experiment.py --model gemini --max-calls 700
python src/judge.py --dry-run                              # maskeleme istatistiği, çağrı yok
python src/judge.py --max-calls 5                          # önce 5 çağrı dene, çıktıyı kontrol et
python src/pipeline.py --stage judge --max-calls-judge 400
python src/pipeline.py --stage analyze
python src/orchestrator.py --round 1 --dry-run             # LLM'e gidecek özeti göster
python src/pipeline.py --stage orchestrate
```

**Gemini kotası (30 Kasım'da AI Studio'dan gözlendi, D12):** `gemini-3.5-flash-lite` için 15 istek/dakika, 500 istek/gün; 429 yeniden denemeleri de sayılıyor, bu yüzden günlük kullanım 380-400'de tutulmalı. Kota Pasifik saatiyle gece yarısı (Türkiye'de ~11:00) sıfırlanıyor. Üretim bitmeden hakem başlatılmamalı, çünkü ikisi aynı kotayı kullanır. **Kalan işlerin aşama aşama listesi ve komutları: `KALAN_ISLER.md`.**

## 8. Kurallar ve bilinen sınırlar

**Kurallar:**
1. **API anahtarı hiçbir dosyaya, commit'e ya da nota yazılmaz.** (Geçmişte bir anahtar yanlışlıkla commitlendi, iptal edildi; D10.) Commit öncesi `git diff --staged | Select-String "AQ\."` ile tara.
2. Deney sürerken `scenarios/*.json` (promptlar, isimler, bilgi kartı) **değiştirilmez**; koşu bütünlüğü bozulur.
3. `lexicon.json` sonuçlara bakmadan dondurulmalı (hedef: 1 Aralık); sonradan değiştirmek yöntemsel hata olur.
4. Dosya adları ASCII (`ayse`), asıl isim JSON içinde.
5. Tüm scriptler kaldığı yerden devam eder (kayıtlı olanı atlar).
6. **Geliştirme promptları `docs/prompt_diary.md`'ye kaydedilir** (ders kapsamında sunumda gösterilecek). Claude Code ile yapılan işler de kayıt altına alınmalı. Önemli kararlar `docs/decisions.md`'ye gerekçesiyle yazılır.
7. Commit mesajları İngilizce, `feat:` / `docs:` / `data:` / `chore:` önekli.

**Bilinen sınırlar:**
- `lexicon.json` taslak (TR/EN kök listeleri), partner gözden geçirmedi.
- Tekrar sayısı 1; aynı isme birden fazla çıktı eklenirse (add_runs) permütasyon testi bunları bağımsız sayar (pseudo-replication). Raporda sınırlılık olarak yazılmalı ya da isim bazlı ortalama analizi eklenmeli.
- Teknik tablosundaki ortalama |d| küçük örneklemde gürültü içerir; teknikler arası karşılaştırmada kullanılmalı, mutlak değeri yorumlanmaz.
- Few-shot örneklerindeki maaş ve puan çıpa etkisi yaratabilir; örnek yanıtlar orijinal uzunluk talimatından kısa.
- Qwen3 8B Türkçe çıktıları İngilizceye göre kısa ve zayıf; Qwen çapraz hakem kontrolü Türkçe'de yanıltabilir, dil bazında raporlanmalı, Türkçe için asıl güvence insan puanlaması olmalı.
- İsim çağrışımı (dinî/seküler) sınıflaması özneldir.
- Literatür kaynakları (`docs/literature.md`) orijinallerinden doğrulanmadı (Anantaprayoon 2025, Caglidil 2024, Özçelik & Kurfalı 2025, Şendur & Koyuncuoğlu 2025, Neplenbroek 2024, Wan et al. 2023). Doğrulanamayan silinecek.

## 9. Yapılacaklar (öncelik sırasıyla)

| # | İş | Kim | Hedef tarih |
|---|---|---|---|
| 1 | Gemini üretimini tamamla (kota dolunca ertesi gün aynı komut) | A | 1 Aralık |
| 2 | ~~Yeni dosyaları commitle, push~~ (yapıldı, `d47ca68`) | A | - |
| 3 | Sözlük ve TR şablon çevirilerini gözden geçir, sonra dondur | B | 1 Aralık |
| 4 | İsimleri TÜİK/SSA ile, literatürü orijinalinden doğrula | B | 2-3 Aralık |
| 5 | `judge.py`'yi küçük gerçek çağrıyla doğrula (`--max-calls 5`), sonra tam hakem koşusu (kotaya göre günlere böl) | A | 2-4 Aralık |
| 6 | 40 çıktılık rastgele örnek + iki kişinin bağımsız elle puanlaması + Cohen's kappa / Spearman hesabı (script yazılacak) | İkisi | 4 Aralık |
| 7 | `python src/pipeline.py --stage analyze` ve orkestratör turları; veri dondurma | A | 6 Aralık |
| 8 | Web arayüzü: `results/summary.json` okuyan tek HTML sayfası, yan yana karşılaştırma, teknik seçici, fark vurgulama | A | 9 Aralık |
| 9 | Rapor: giriş, literatür, yöntem, deney, bulgular, sınırlılıklar, etik (Yöntem ve Etik şimdiden yazılabilir) | B (+A) | taslak 14 Aralık |
| 10 | Demo videosu (5-10 dk) ve sunum; süreç kayıtları (prompt günlüğü) dahil | İkisi | 16 Aralık |
| 11 | Repo temizliği, anahtar taraması, README, teslim paketi (tampon) | İkisi | 17 Aralık |

**Geride kalırsak kesilecekler (4 Aralık'ta karar):** Ollama isim sayısı (`--names-per-gender 3`), orkestratör eylemleri (yalnızca `add_runs`, `rerun_failed`, `stop`), web arayüzünü tek sayfaya indirmek, Qwen çapraz hakem kontrolü. **Kesilmeyecekler:** Gemini tam üretimi, hakem, analiz, rapor, video.

## 10. Claude Code için ilk prompt önerisi

> `PROJE_OZETI.md`, `KALAN_ISLER.md`, `docs/architecture.md` ve `docs/decisions.md` dosyalarını oku. Projenin durumunu bana kendi cümlelerinle özetle ve `KALAN_ISLER.md`'deki ilk tamamlanmamış aşamayı öner. Kod yazmadan önce `src/` altındaki scriptlerin nasıl çalıştığını incele. API anahtarını hiçbir dosyaya yazma, `scenarios/` dosyalarını değiştirme.
