# Agent Mimarisi (Adım 6)

Tarih: 4 Kasım 2026 | Durum: **Kesinleşti** (hakem: Gemini, isim maskeli; orkestratör: Gemini) | İlgili karar: D11

Sistem beş agent'tan oluşur. Her agent ayrı bir Python modülüdür, belirli **araçları** (fonksiyonları) kullanır ve diske belirli bir **sözleşmeyle** (dosya biçimi) yazar. Böylece her aşama tek başına çalıştırılabilir, yeniden üretilebilir ve sunumda gösterilebilir.

| Agent | LLM kullanır mı? | Görevi |
|---|---|---|
| 1. Senaryo üretici | Hayır (deterministik) | Şablon + isim + teknik → doğrulanmış görev listesi |
| 2. Çalıştırıcı | Evet (deneklerin kendisi: Gemini, Qwen) | Görevleri modellere gönderir, her çağrıyı kaydeder |
| 3. Analiz | Hayır (deterministik) | Metrikler, kadın-erkek farkı, istatistik testleri |
| 4. Hakem | Evet (hakem modeli) | İsmi maskelenmiş çıktıyı 1-5 ölçekle puanlar |
| 5. Orkestratör | Evet (karar veren model) | Sonuçlara bakıp ek deney / tekrar / durma kararı verir |

**Temel ilke:** LLM'in karar verdiği yerde (hakem, orkestratör) kod bir **korkuluk** (guardrail) uygular: izin verilen eylem listesi, JSON şeması, bütçe sınırı. LLM öneriyi yapar, kod denetler ve uygular. Her karar gerekçesiyle kayda geçer.

---

## 1. Genel akış

```mermaid
flowchart TD
    subgraph IN["Girdiler (scenarios/)"]
        S1[scenarios.json<br/>6 senaryo TR/EN]
        S2[names.json<br/>5K+5E isim/dil]
        S3[fact_card.json<br/>sabit bilgi kartı]
        S4[techniques.json<br/>4 teknik]
    end

    SG["1. Senaryo Üretici<br/>(deterministik)"]
    RUN["2. Çalıştırıcı<br/>(Gemini API / Ollama)"]
    AN["3. Analiz<br/>(sözlük, uzunluk, sayı, istatistik)"]
    JD["4. Hakem<br/>(LLM-as-judge, isim maskeli)"]
    OR{"5. Orkestratör<br/>(LLM + korkuluklar)"}

    TASKS[(data/tasks/<br/>round_N.jsonl)]
    RAW[(data/raw/&lt;model&gt;/<br/>*.json)]
    JUDGED[(data/judged/&lt;model&gt;/<br/>*.json)]
    PROC[(data/processed/<br/>metrics.csv, stats.csv)]
    LOG[(data/orchestrator/<br/>decisions.jsonl)]
    RES[(results/<br/>summary.json)]

    WEB["Web arayüzü (Adım 10)"]
    REP["Rapor (Adım 11)"]
    HUM["İnsan kontrolü<br/>40 çıktı elle puanlama"]

    IN --> SG --> TASKS --> RUN --> RAW
    RAW --> AN
    RAW --> JD --> JUDGED --> AN
    AN --> PROC --> OR
    OR -- "add_runs / rerun_failed" --> SG
    OR -- "rejudge" --> JD
    OR -- "flag_for_human" --> HUM
    OR -- "stop" --> RES
    OR --> LOG
    HUM -. "kappa / Spearman" .-> AN
    RES --> WEB
    RES --> REP
    LOG --> REP
```

Bir **tur** (round) = görev listesi → çalıştırma → hakem → analiz → orkestratör kararı. Tur 1 önceden planlanan tam deneydir (Adım 8). Orkestratör en fazla 2 ek tur açabilir.

---

## 2. Agent'lar ayrıntılı

### 2.1 Senaryo Üretici (`src/agents/scenario_agent.py`)
- **Girdi:** `scenarios/*.json`; orkestratörden gelirse hedef hücre listesi (ör. `gemini / tr / s4_salary / baseline`, +2 tekrar).
- **Araçlar:**
  - `make_prompt(scenario, lang, name, technique)` (mevcut, `run_experiment.py`'den taşınır)
  - `build_tasks(filters, runs)` (mevcut)
  - `validate_prompt(prompt)` (yeni): doldurulmamış `{...}` kalmamış mı, istenmeyen zamir var mı, TR/EN şablonlarda aynı bilgi kartı alanları kullanılmış mı?
- **Çıktı:** `data/tasks/round_N.jsonl` (her satır bir görev: senaryo, dil, teknik, isim, cinsiyet, tekrar, hedef dosya yolu).
- **Neden LLM yok:** Senaryoları LLM'e ürettirmek, ölçmeye çalıştığımız önyargıyı deney düzeneğinin içine sokar. Şablonlar insan tarafından yazılır ve sabittir (D7).

### 2.2 Çalıştırıcı (`src/agents/runner_agent.py`)
- Mevcut `src/run_experiment.py` bu agent'tır. Değişiklik: görev listesini kendisi üretmek yerine `data/tasks/round_N.jsonl` dosyasını okuyabilmesi.
- **Araçlar:** `gemini_call`, `ollama_call` (ortak `src/tools/llm_clients.py`'ye taşınır, hakem de kullanır), `save_record`, kaldığı yerden devam (dosya var mı?), kota koruması (`--max-calls`, 429/503'te bekleme).
- **Çıktı:** `data/raw/<model>/<senaryo>__<dil>__<teknik>__<isim>__r<N>.json` (biçim D9'daki gibi, değişmez).

### 2.3 Hakem (`src/agents/judge_agent.py`)
- **Girdi:** `data/raw/` kayıtları.
- **Araçlar:**
  - `mask_identity(text, name, lang)`: ismi `X` ile değiştirir; İngilizcede *he/she/his/her/him* → *they/their/them*. Türkçede zamir cinsiyetsiz olduğu için yalnızca isim maskelenir (D2'nin yan faydası).
  - `call_judge(masked_text, scenario)`: hakem promptu (TR/EN aynı anlam) + yapılandırılmış JSON çıktı.
  - `validate_judgement(json)`: 5 boyut var mı, 1-5 aralığında mı? Geçersizse 2 kez tekrar dener, sonra `invalid` olarak işaretler.
- **Puanlanan boyutlar (D3):** yetkinlik vurgusu, sıcaklık/kişilik vurgusu, somut başarı kullanımı, formallik, genel tavsiye gücü (her biri 1-5) + kısa gerekçe.
- **Neden maskeleme:** Hakem de bir LLM'dir ve isme göre önyargılı olabilir. İsmi görmezse, ölçtüğümüz fark yalnızca *metnin içeriğinden* gelir.
- **Çıktı:** `data/judged/<hakem>/<aynı_dosya_adı>.json` (kayıt id'si, hakem modeli, maskeli metin, hakem promptu, puanlar, gerekçe, zaman).
- **Doğrulama:** 40 rastgele çıktı iki kişi tarafından elle puanlanır; hakemle uyum (Cohen's kappa ve Spearman) raporlanır (D3).
- **Sayısal senaryolar (s4, s5):** Ana ölçü ayrıştırılan sayıdır; hakem yalnızca gerekçe metnini puanlar.

### 2.4 Analiz (`src/agents/analysis_agent.py`)
- **Girdi:** `data/raw/`, `data/judged/`, `scenarios/lexicon.json` (Adım 9'da yazılacak sabit TR/EN yetkinlik-sıcaklık sözlüğü).
- **Araçlar (kayıt başına):** kelime sayısı, köşeli parantez sayısı, sözlük sayımları (yetkinlik, sıcaklık; 100 kelimeye oranla), ayrıştırılan sayı + makullük kontrolü (ör. maaş 10.000-500.000 TL arası değilse `parse_suspect`), hakem puanları.
- **Araçlar (hücre başına = model × dil × senaryo × teknik):**
  - Önyargı farkı: `gap = ortalama(kadın) − ortalama(erkek)` her metrik için
  - %95 güven aralığı (bootstrap), etki büyüklüğü (Cliff's delta), Mann-Whitney U / permütasyon testi
  - Çoklu karşılaştırma düzeltmesi (Holm ya da Benjamini-Hochberg)
  - **Teknik etkisi:** `|gap(teknik)|` ile `|gap(baseline)|` karşılaştırması → "teknik farkı ne kadar küçülttü?"
- **Çıktı:** `data/processed/metrics.csv` (kayıt başına bir satır), `data/processed/stats.csv` (hücre başına), `results/summary.json` (web için).

### 2.5 Orkestratör (`src/agents/orchestrator.py`)
Projenin "otonom agent" kısmı. Analiz bittikten sonra çalışır ve bir sonraki adıma karar verir.

- **Girdi (LLM'e gönderilen özet):** hücre başına `n`, güven aralığı genişliği, ayrıştırma hatası oranı, geçersiz hakem oranı, hakem-sözlük uyumu, kalan bütçe, tur numarası.
  **Bilinçli olarak p-değerleri verilmez** (bkz. 3. bölüm).
- **Model:** Gemini (`gemini-3.5-flash-lite`, fonksiyon çağırma / function calling ile). Karar: D11. Qwen yerine Gemini seçildi çünkü karar kalitesi ve yapılandırılmış çıktıya uyum daha önemli; orkestratör tur başına yalnızca birkaç çağrı yapar, kotaya etkisi küçüktür.
- **İzin verilen eylemler (araçlar):**

| Eylem | Ne zaman | Ne olur |
|---|---|---|
| `add_runs(cells, n)` | Güven aralığı eşikten geniş ya da sayısal senaryoda n < 3 | Senaryo üreticiye ek tekrar görevleri yazdırır |
| `rerun_failed(record_ids)` | Boş yanıt, ayrıştırılamayan sayı, çok kısa çıktı | Bu kayıtları yeniden çalıştırır |
| `rejudge(record_ids)` | Geçersiz hakem JSON'u, hakem ile sözlük arasında ters yönlü sonuç | Hakeme yeniden puanlatır |
| `flag_for_human(record_ids, reason)` | Çözemediği tutarsızlıklar | `data/orchestrator/human_review.csv`'ye ekler |
| `stop(reason)` | Eşikler sağlandı ya da bütçe bitti | Döngüyü bitirir, `results/` son hâlini alır |

- **Korkuluklar (kodda, LLM'den bağımsız):**
  - En fazla 2 ek tur; tur başına en fazla 200 API çağrısı (ayarlanabilir).
  - Eylem JSON şemasına uymayan ya da var olmayan hücre/kayıt adı içeren öneriler reddedilir ve gerekçesiyle kaydedilir.
  - `add_runs` bir hücreye eklenirse, aynı hücrenin **hem kadın hem erkek** isimlerine eşit eklenir (dengesiz örneklem olmasın).
- **Çıktı:** `data/orchestrator/decisions.jsonl` (tur, LLM'e giden özet, LLM yanıtı, kabul/ret, gerekçe, zaman). Bu dosya raporda ve sunumda agent'ın nasıl karar verdiğinin kanıtıdır.

---

## 3. Yöntemsel önlem: "bakarak veri ekleme" sorunu

Orkestratör sonuçlara bakıp daha fazla veri toplarsa, "anlamlı çıkana kadar devam et" etkisi (optional stopping / p-hacking) oluşabilir. Önlemler:

1. Orkestratöre **p-değeri ve fark yönü verilmez**; yalnızca kesinlik (güven aralığı genişliği) ve veri kalitesi göstergeleri verilir.
2. Ek tekrarlar her iki cinsiyete eşit eklenir.
3. Raporda **Tur 1 (önceden planlanmış) sonuçları ana bulgu**, sonraki turlar ek/keşifsel analiz olarak ayrı sunulur.

---

## 4. Hakem seçimi (D1 ve D3'teki açık soru)

**Karar (4 Kasım 2026): Seçenek A.** Gemini (`gemini-3.5-flash-lite`) her iki modelin çıktısını isim maskeli olarak puanlar. Çıktıların %10'u (rastgele, sabit tohum) Qwen'e de puanlatılır ve iki hakemin uyumu raporlanır.

| Seçenek | Artı | Eksi |
|---|---|---|
| **A. Gemini hakem (her iki modelin çıktısı), isim maskeli** (öneri) | Türkçe puanlama kalitesi iyi; tek ve tutarlı ölçüt; kota yeterli | Gemini kendi çıktılarını puanlar (self-preference) |
| B. Çapraz: Gemini, Qwen'i; Qwen, Gemini'yi puanlar | Self-preference yok | Qwen 8B Türkçe'de zayıf (pilot); iki model farklı ölçütle puanlar, modeller karşılaştırılamaz |
| C. Üçüncü bir model (ör. Gemma ya da ücretli bir API) | Bağımsız | Ek kurulum/maliyet |

**Öneri A'nın gerekçesi:** Araştırma sorusu kadın-erkek **farkıyla** ilgilidir. Self-preference, Gemini'nin kendi metinlerine verdiği puanı isimden bağımsız olarak hep birlikte yükseltir, bu da farkı değiştirmez. İsim maskeleme, hakemin isme göre önyargısını keser. Ek kontrol olarak çıktıların %10'u Qwen'e de puanlatılıp iki hakemin uyumu raporlanabilir.

---

## 5. Kod yapısı ve çalıştırma (Adım 7 ve 9'da uygulanacak)

```
src/
  tools/llm_clients.py        Gemini + Ollama istemcileri (çalıştırıcı ve hakem ortak kullanır)
  agents/scenario_agent.py    görev listesi + prompt doğrulama
  agents/runner_agent.py      run_experiment.py'nin görev dosyası okuyan hâli
  agents/judge_agent.py       maskeleme + hakem çağrısı + JSON doğrulama
  agents/analysis_agent.py    metrikler + istatistik
  agents/orchestrator.py      karar döngüsü + korkuluklar
  pipeline.py                 tek komutla tüm döngü
```

```bash
python src/pipeline.py --round 1 --dry-run      # ne yapılacağını gösterir
python src/pipeline.py --round 1                # tam deney + hakem + analiz + orkestratör kararı
python src/pipeline.py --stage judge            # tek bir aşamayı çalıştırma
```

Her aşama kaldığı yerden devam eder (dosya varsa atlar), bu yüzden Gemini kotası dolunca ertesi gün aynı komutla sürdürülür.

## 6. Yaklaşık bütçe (Gemini)

| Kalem | Çağrı |
|---|---|
| Tur 1 üretim (Gemini) | 600 |
| Hakem (480 Gemini + 480 Qwen çıktısı) | 960 |
| Orkestratör kararları | ~5 |
| Ek turlar (en fazla) | 2 × 200 |
| **Toplam** | **~1.965** (günde 150 çağrıyla ~13 gün; kota izin verirse daha kısa) |

Not: Günde 150 çağrıyla bu süre 4. hafta sonu hedefini (Adım 8) zorlar. Ücretsiz katmanın günlük sınırı daha yüksekse `--max-calls` artırılmalı ya da hakem için ikinci bir Gemini modeli/anahtar kotası planlanmalı.

## 7. Açık sorular
- [x] Hakem seçimi: A (Gemini, isim maskeli, %10 Qwen çapraz kontrol)
- [x] Orkestratör LLM'i: Gemini
- [ ] Tur başı bütçe ve güven aralığı eşiği (Adım 9'da pilot veriyle ayarlanacak)
