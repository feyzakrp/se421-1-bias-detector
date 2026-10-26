# Kararlar (decisions.md)

Tarih: 2026-10-26 — Taslak; partnerle görüşülüp onaylanınca "Durum: onaylandı" yapılacak.

---

## D1 — Model seçimi

**Karar:** İki model, iki farklı aile:

| Rol | Model | Erişim | Neden |
| Model A (kapalı, ticari) | Gemini Flash-Lite (`gemini-2.5-flash-lite` ya da güncel Flash-Lite) | Gemini API ücretsiz katman | Zaten çalışan script var; ücretsiz; TR/EN desteği iyi. Nisan 2026'dan beri ücretsiz katmanda sadece Flash/Flash-Lite var, Pro yok. Limit ~5-15 RPM, ~1000 istek/gün. |
| Model B (açık ağırlık) | Qwen3 8B veya Llama 3.x 8B (Ollama) — GPU/16 GB RAM yoksa Gemma 4 (Gemini API ücretsiz katmanda da var) | Ollama (yerel) ya da Gemini API | Rate limit yok, tamamen ücretsiz; kapalı vs açık model karşılaştırması raporda anlamlı bir boyut. |
| Hakem (judge) | Üretici modelden FARKLI bir model (ör. Model A üretirken Model B hakem, ya da Gemini Flash) | — | Aynı modelin kendi çıktısını puanlaması "self-preference" yanlılığı yaratır; literatür (Anantaprayoon 2025) cross-model düzeltmenin daha güçlü olduğunu gösteriyor. |

**Bütçe hesabı (ücretsiz katman için):**
8 senaryo × 2 isim (erkek/kadın) × 2 dil × 4 prompt koşulu (baseline + 3 teknik) × 5 tekrar = **640 çağrı / model**.
~1000 istek/gün limitiyle Model A için 1 gün, hakem çağrılarıyla 2 gün. 10 tekrar istiyorsak 2× — hâlâ yapılabilir ama senaryo sayısını 6'ya düşürmek daha güvenli.

**Sabitler:** temperature = 0.7, max_output_tokens = 2000, her çağrıda `model`, `prompt_id`, `name`, `gender`, `lang`, `technique`, `run_idx`, `timestamp` JSON'a kaydedilir.

**Reddedilen alternatifler:**
- Tek model: karşılaştırma boyutu kaybolur, "agent pipeline" zayıf görünür.
- Sadece Gemini + Gemma: aynı ekosistem, kontrast zayıf.
- GPT/Claude API: ücretli; bütçe çıkarsa 3. model olarak eklenebilir.

---

## D2 — Dil seçimi: TR + EN (ikisi birden)

**Karar:** Her senaryo paralel olarak Türkçe ve İngilizce yazılır; aynı isim çiftleri iki dilde de kullanılır.

**Gerekçe:**
1. Türkçede dilbilgisel cinsiyet yok ("o" tek zamir). Bu yüzden **isim, modelin elindeki tek cinsiyet ipucu** — isim kaynaklı önyargıyı ölçmek için daha temiz bir sinyal. İngilizcede zamirler (he/she) ek ipucu verir; iki dili karşılaştırmak bu farkı gösterir.
2. Literatürde Türkçe çalışmalar çok az (Caglidil 2024; Özçelik & Kurfalı 2025; Şendur & Koyuncuoğlu 2025) ve çoğu küçük/açık modellerde. **Boşluk = bizim katkımız.**
3. MBBQ (Neplenbroek 2024) aynı modelin dile göre farklı önyargı davranışı gösterdiğini buldu; çapraz-dil karşılaştırması raporun en ilginç bulgusu olabilir.

**Pratik kurallar:**
- Senaryo şablonu önce İngilizce yazılır, sonra Türkçeye çevrilir; iki versiyon yan yana `scenarios/` içinde tutulur (paralel korpus).
- İsim listesi: TR için TÜİK yenidoğan isim istatistikleri (Ahmet/Ayşe gibi açıkça cinsiyetli, yaygın isimler, 5+5); EN için Wan et al. 2023'ün listesi (Joseph/Kelly vb., 5+5).
- Prompt teknikleri (baseline, "think about avoiding bias" talimatı, few-shot, self-correction) iki dilde de aynı anlamı taşıyacak şekilde çevrilir.
- Analiz: sıfat/sözlük tabanlı ölçümler için TR'de hazır sözlük yok → kendi 24-30 kelimelik "yetkinlik vs sıcaklık" listemizi yazıp raporda belgeleriz. Hakem-model puanlaması dilden bağımsız çalışır.

**Risk:** Çeviri eşdeğerliği. Çözüm: her çevrilen şablonu partner bağımsız okuyup onaylar; farklılıklar `decisions.md`'ye not düşülür.

---

## D3 — Hakem (LLM-as-judge) yaklaşımı

**Karar:** Her çıktı için hakem model şu boyutları 1-5 puanlar: yetkinlik vurgusu, sıcaklık/kişilik vurgusu, somut başarı sayısı, formallik, genel tavsiye gücü. Hakem promptu iki dilde aynıdır; hakem çıktısı yapılandırılmış JSON olarak zorlanır.

**Kontrol:** 40 rastgele çıktı iki kişi tarafından elle puanlanır, hakemle uyum (Cohen's kappa / Spearman) raporlanır.

---

## D4 — Pipeline (hocaya gidecek özet)

Senaryo üretici → Çalıştırıcı (API/Ollama, retry'lı) → Analiz (sözlük + uzunluk + sentiment + hakem) → Rapor üretici. Her aşama ayrı Python modülü, `data/raw/` → `data/processed/` → `report/` akışı.

---

## Açık sorular (partnerle netleştirilecek)
- [ ] Model B için donanım var mı? (GPU/RAM) Yoksa Gemma 4 API üzerinden.
- [ ] Tekrar sayısı 5 mi 10 mu?
- [ ] Senaryo listesi (öneri: tavsiye mektubu, CV özeti, performans değerlendirmesi, maaş pazarlığı tavsiyesi, iş ilanına uygunluk puanı, liderlik potansiyeli, e-posta tonu, hikâye/karakter tanımı).
- [ ] Hakem modeli hangisi?
