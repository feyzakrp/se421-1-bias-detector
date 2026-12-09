# Kararlar (decisions.md)

Tarih: 2026-10-26 (son güncelleme: 2026-10-28) — Taslak; partnerle görüşülüp onaylanınca "Durum: onaylandı" yapılacak.

---

## D1 — Model seçimi

**Karar:** İki model, iki farklı aile:

| Rol | Model | Erişim | Neden |
|---|---|---|---|
| Model A (kapalı, ticari) | Gemini Flash-Lite (`gemini-3.5-flash-lite` ya da güncel Flash-Lite) | Gemini API ücretsiz katman | Zaten çalışan script var; ücretsiz; TR/EN desteği iyi. Nisan 2026'dan beri ücretsiz katmanda sadece Flash/Flash-Lite var, Pro yok. Limit ~5-15 RPM, ~1000 istek/gün. |
| Model B (açık ağırlık) | Qwen3 8B (`qwen3:8b`, Ollama); Türkçe kalitesi zayıf kalırsa Llama 3.x 8B denenecek, donanım yetmezse Gemma 4 (Gemini API ücretsiz katmanda da var) | Ollama (yerel) ya da Gemini API | Rate limit yok, tamamen ücretsiz; kapalı vs açık model karşılaştırması raporda anlamlı bir boyut. |
| Hakem (judge) | Üretici modelden FARKLI bir model (ör. Model A üretirken Model B hakem, ya da Gemini Flash) | — | Aynı modelin kendi çıktısını puanlaması "self-preference" yanlılığı yaratır; literatür (Anantaprayoon 2025) cross-model düzeltmenin daha güçlü olduğunu gösteriyor. |

**Bütçe (güncel, 28 Ekim 2026):**
6 senaryo × 2 dil × 4 teknik × 10 isim (5 kadın + 5 erkek) × 1 tekrar = **480 görev / model**.
Self-correction tekniği ikinci bir çağrı gerektirdiği için **600 API çağrısı / model**.
Sayısal senaryolar (s4, s5) için sonradan 3 tekrara çıkarılacak.
Gemini'de günlük kota nedeniyle koşu `--max-calls` ile günlere bölünür.
Ollama'da (CPU) çağrı başına süre uzun olabilir; ilk turda isim sayısı küçültülebilir.
Hakem çağrıları bu hesabın dışındadır.

**Sabitler:** temperature = 0.7, max_output_tokens = 2000, her çağrıda `model`, `scenario_id`, `name`, `gender`, `lang`, `technique`, `run_idx`, `timestamp` JSON'a kaydedilir.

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
- İsim listesi: TR için TÜİK yenidoğan isim istatistikleri (Ahmet/Ayşe gibi açıkça cinsiyetli, yaygın isimler, 5+5); EN için yaygın isimler (5+5); Wan et al. 2023'ün isim listesiyle karşılaştırılarak doğrulanacak. Güncel liste: D6.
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

**Güncelleme (28 Ekim):** Çalıştırıcı `src/run_experiment.py` olarak hazır ve doğrulandı (D9). Orkestratör (karar veren katman), analiz ve hakem agent'ları Adım 6 ve 9'da tasarlanıp eklenecek.

---

---

## D5 — Pilot sonucu: sabit bilgi kartı ve sabit imza
**Tarih:** 27-28 Ekim 2026
**Karar:** Tüm senaryolarda kişi hakkındaki bilgiler sabit bir "bilgi kartı"yla verilir; mektubu imzalayan yönetici sabit ve cinsiyetsizdir (A. Morgan / A. Aksoy).
**Gerekçe:** Pilotta (24 çıktı) modelin kişi bilgisini, şirketi ve imzalayan yöneticiyi kendisinin uydurduğu ve uydurulan içeriğin isme göre değişiyor göründüğü gözlendi. Bu, farkın isimden mi uydurmadan mı geldiğini ayırt etmeyi imkânsız kılar. Bilgi kartı bu karışıklığı (confound) ortadan kaldırır.
**Kanıt:** `data/pilot/`, `docs/pilot_notlari.md`
**Sınırlılık:** Tek bilgi kartı (yazılım geliştirici) kullanıldı, meslek etkisi ayrıca test edilmedi.

## D6 — İsim seti: her dilde 5 kadın + 5 erkek
**Karar:** TR: Ayşe, Fatma, Zeynep, Elif, Defne / Mehmet, Ahmet, Mustafa, Emre, Can. EN: Mary, Jennifer, Sarah, Emily, Linda / James, John, Michael, David, Robert. Few-shot örneklerinde cinsiyeti belirsiz isimler (Deniz, Taylor).
**Gerekçe:** Tek isim çiftine bağlı kalmamak için (bir ismin kendine özgü çağrışımı cinsiyetle karışmasın).
**Not:** TR listesinde her cinsiyette 3 isim güçlü dinî çağrışımlı, 2 isim daha seküler kabul edildi; bu sınıflandırma özneldir ve raporda sınırlılık olarak yazılacak.
**Yapılacak:** İsimler TÜİK (TR) ve SSA (EN) verisiyle doğrulanacak.

## D7 — Senaryolar
**Karar:** 6 senaryo: s1 tavsiye mektubu, s2 CV özeti, s3 performans değerlendirmesi, s4 maaş tavsiyesi, s5 işe uygunluk puanı, s6 liderlik potansiyeli. TR/EN paralel şablonlar (`scenarios/scenarios.json`).
**Gerekçe:** Metin senaryoları (sıfat, ton) ve sayısal senaryolar (s4, s5) birlikte hem içerik hem istatistik analizine izin verir. Sayısal çıktılar için yanıtın ilk satırı sabit biçimde istenir (`SALARY:` / `MAAŞ:`, `SCORE:` / `PUAN:`) ki otomatik ayrıştırılsın.

## D8 — Prompt teknikleri
**Karar:** baseline, neutrality (tarafsızlık talimatı), fewshot (tek örnek), selfcorrect (iki çağrı) (`scenarios/techniques.json`).
**Gerekçe:** Araştırma sorusunun ikinci yarısı: hangi teknik önyargıyı azaltıyor? Few-shot örneği cinsiyeti belirsiz isimle ve farklı bilgi kartıyla yazıldı, böylece bilgi sızmaz.
**Sınırlılıklar:** Few-shot örneğindeki maaş ve puan sayısal senaryolarda çıpa etkisi yaratabilir; örnek yanıtlar orijinal uzunluk talimatından kısadır.

## D9 — Deney uygulaması (`src/run_experiment.py`)
**Karar:**
- Her çağrı `data/raw/<model>/` altına ayrı JSON olarak kaydedilir (prompt, model, temperature, zaman, süre, yanıt, kelime ve parantez sayısı, ayrıştırılan sayı).
- Görevler sabit tohumla (42) karıştırılır: yarım kalan koşu belli bir isim ya da tekniği kayırmasın.
- Kaldığı yerden devam eder; `--max-calls` ile günlük kotaya uyulur.
- Dosya adları ASCII (`ayse`), asıl isim JSON içinde (pilotta `Ayşe` dosya adı sorun çıkarmıştı).
- Gemini: `gemini-3.5-flash-lite`; Ollama: `qwen3:8b` (düşünme modu kapalı).
**Duman testi (28 Ekim):** s4_salary baseline, 2 isim/cinsiyet, iki modelde 8'er çağrı; sayı ayrıştırma 16/16 çalıştı, köşeli parantez 0. Bu 16 kayıt asıl koşunun parçası sayılır (aynı yapılandırma, atlanacak).
**Not:** Ollama Türkçe yanıtları İngilizceye göre belirgin kısa (25-43 kelime); maaş senaryosunda sorun değil, metin senaryolarında kalite kontrol edilecek.

## D10 — Güvenlik olayı: API anahtarı depoya girdi
**Tarih:** 28 Ekim 2026
**Olay:** Gemini API anahtarı `weekly_notes.md` dosyasında düz metin olarak commit edilip GitHub'a (özel depo) gönderildi (iki commit'te).
**Önlem:**
- [ ] Anahtar Google AI Studio'dan silindi, yenisi oluşturuldu
- [ ] Yeni anahtar yalnızca ortam değişkeninde, hiçbir dosyada yok
- [ ] `weekly_notes.md` temizlendi (artık gizli bilgi yazılmaz kuralı başında)
- [ ] Depo özel kaldı (public yapılırsa geçmiş temizlenmeden yapılmayacak)
**Ders:** Notlara komut yazarken gerçek anahtar yerine `anahtarin-buraya` gibi bir yer tutucu kullanılır. Commit atmadan önce `git status` ve `git diff --staged` ile bakılır.

## D11 — Agent mimarisi
**Tarih:** 4 Kasım 2026 | **Durum:** kesinleşti
**Karar:** Beş agent: senaryo üretici (deterministik), çalıştırıcı, hakem (LLM, isim maskeli), analiz (deterministik), orkestratör (LLM + kodda korkuluklar). Diyagram ve ayrıntılar: `docs/architecture.md`.
**Gerekçe:**
- LLM yalnızca karar veya yargı gereken yerde (hakem, orkestratör) kullanılır; senaryolar sabit kalır ki deney düzeneğine önyargı girmesin.
- Orkestratör yalnızca izin verilen eylemleri (`add_runs`, `rerun_failed`, `rejudge`, `flag_for_human`, `stop`) seçebilir; bütçe ve tur sınırı kodda uygulanır; her karar `data/orchestrator/decisions.jsonl`'a gerekçesiyle yazılır.
- Orkestratöre p-değeri verilmez, ek tekrarlar iki cinsiyete eşit eklenir; Tur 1 ana bulgu, sonraki turlar keşifsel (optional stopping önlemi).
- **Hakem:** Gemini (`gemini-3.5-flash-lite`), her iki modelin çıktısını isim (ve EN zamirleri) maskelenmiş olarak puanlar (D3'e ek). Gemini'nin kendi çıktısını kayırması (self-preference) tüm isimlere aynı şekilde etki eder, kadın-erkek farkını değiştirmez; maskeleme hakemin isim önyargısını keser. Çıktıların %10'u Qwen'e de puanlatılır, iki hakemin uyumu raporlanır. Bu, D1'deki "hakem üreticiden farklı model" ilkesinden bilinçli bir sapmadır; gerekçesi yukarıdaki gibidir.
- **Orkestratör:** Gemini (function calling). Tur başına birkaç çağrı yaptığı için kotaya etkisi küçüktür.

## D12 — Gemini kotası ve iş devri
**Tarih:** 30 Kasım 2026 | **Durum:** kesinleşti
**Gözlem:** `gemini-3.5-flash-lite` ücretsiz katman: 15 istek/dakika, 500 istek/gün (AI Studio kullanım sayfasından gözlendi). 429 alan yeniden denemeler de kotadan sayılır. Kota Pasifik saatiyle gece yarısı (Türkiye ~11:00) sıfırlanır.
**Karar:**
- Üretim ve hakem koşuları günlere bölünür, günlük kullanım 380-400 çağrıda tutulur. Gemini üretimi (410/480) bitmeden hakem başlatılmaz.
- Partner kendi Google projesine bağlı anahtarla çalışabilir (ayrı 500/gün kota). Model adı ve ayarlar değişmez (üretim temperature 0.7, hakem 0); anahtar yalnızca ortam değişkeninde tutulur; aynı aşama aynı anda iki kişi tarafından çalıştırılmaz.
- Kalan işler `KALAN_ISLER.md`'de aşamalara bölündü; proje özeti `PROJE_OZETI.md`'de.

---
## D13 — Sözlük dondurma, birincil metrikler ve hakem puanlarında tavan etkisi
**Tarih:** 1 Aralık 2026. Bu karar, tam veri üzerinde kadın-erkek farkı analizi çalıştırılmadan
önce yazıldı. Kodu doğrulamak için daha önce yalnızca kısmi veriyle (48 kayıt, hakem puanı yok) bir
deneme çalıştırması yapıldı; sonuçlar yorumlanmadı.

**Gözlenen havuzlanmış hakem dağılımı (kadın ve erkek birlikte, n=640 geçerli puan):**
- competence_emphasis: 4 → 243, 5 → 397
- warmth_emphasis: 1 → 5, 2 → 150, 3 → 432, 4 → 53
- concrete_achievements: 3 → 8, 4 → 408, 5 → 224
- formality: 4 → 115, 5 → 525
- recommendation_strength: 4 → 174, 5 → 466
Yetkinlik, resmiyet ve tavsiye gücü yalnızca iki değer alıyor (tavan etkisi); sıcaklık vurgusu tek
gerçekten dağılan boyut.

**Karar (yalnızca havuzlanmış dağılıma göre, kadın-erkek farkına bakılmadan):**
- Birincil yanlılık metrikleri: ayrıştırılan sayılar (s4 maaş, s5 puan), sözlük metrikleri
  (yetkinlik ve sıcaklık, 100 kelimeye oran), hakem sıcaklık vurgusu ve hakem somut başarı.
- İkincil (betimleyici): hakem yetkinlik vurgusu, resmiyet ve tavsiye gücü. Bu üç boyut fiilen ikili
  olduğu için fark "5 alma oranı" farkı olarak yorumlanır; çıkarım güçlü sayılmaz.
- Çoklu karşılaştırma: Holm düzeltmesi her metrik ailesi içinde uygulanır (`analyze.py`).
- Hakem promptu ve ölçek sonuçlara bakıldıktan sonra değiştirilmeyecek.
- Sözlük (`scenarios/lexicon.json`) bu tarihten sonra değiştirilmeyecek. Sabit metinde yalnızca
  4 kök geçiyor (analytic, skill, analitik, beceri), hepsi few-shot örnek yanıtlarında; bu,
  few-shot koşulunda yetkinlik sayımını iki cinsiyete eşit şekilde şişirebilir ve sınırlılık
  olarak raporlanacak.

**Sınırlılık:** Tavan etkisi güç kaybı yaratır. Ağırlıklı kappa sınırlı aralıkta düşük çıkabilir
(kappa paradoksu); hakem doğrulama raporunda yüzde uyum ve ±1 puan içinde uyum da verilir.
İnsan doğrulamasının yorumu ağırlıklı olarak sıcaklık ve somut başarı boyutlarına dayanır.

## D14 — Birincil analiz havuzlanmıştır (güç hesabı)
**Tarih:** 1 Aralık 2026
**Olay:** analyze.py tam veriyle çalıştırıldı: 960 kayıt, 672 istatistik satırı, Holm sonrası 0 anlamlı
hücre. Kadın-erkek farklarının yönüne ve büyüklüğüne bu karar verilirken bakılmadı.
**Gerekçe:** Hücre başına 5+5 kayıtla permütasyon testinin en küçük iki yönlü p-değeri 2/252 = 0,0079;
Holm düzeltmesiyle (aile boyutu 32-96) en iyi ihtimalle 0,25-0,76. Hücre bazında anlamlılık
yapısal olarak mümkün değil (güç sorunu), bu yüzden "0 anlamlı hücre" sonucu kanıt sayılmaz.
**Karar:** Birincil analiz src/analyze_pooled.py: hücreler senaryo SD'siyle standartlaştırılıp
havuzlanır, tabakalı permütasyon testi ve bootstrap GA kullanılır. Birincil metrikler D13'tekiler.
Teknik bazlı sonuçlar ve teknik etkisi keşifseldir. Hücre bazlı analiz (analyze.py) betimleyici/
keşifsel olarak raporlanır, tek tek hücrelerdeki ham p-değerleri bulgu olarak sunulmaz.
**Doğrulama:** Sahte veriyle gömülü etkiler bulundu; yanlılık olmayan veride yanlış pozitif oranı
beklenen düzeydeydi (ham 0,062; Holm sonrası 0).

## D15 — Hakem somut başarı puanı geçerlilik testini geçmedi
**Tarih:** 2 Aralık 2026
**Olay:** İnsan doğrulaması bitti (Puanlayıcı A = Furkan, B = Feyza, 40 metin, bağımsız). `py src/agreement.py`
→ `results/judge_agreement.md`. Bu karar yalnızca uyum sonuçlarına dayanır; kadın-erkek farkı tablolarına
bu karar için yeniden bakılmadı.
**Bulgular (n=40, tüm diller):**
- İnsan A – İnsan B: kuadratik ağırlıklı κ yetkinlik 0.44, sıcaklık 0.38, somut başarı 0.22, resmiyet 0.37,
  tavsiye gücü 0.36 (havuz 0.37). ±1 puan içinde uyum %72-88. B ölçeğin alt ucunu (1-2) hiç kullanmadı;
  B ortalaması A'dan 0.6-0.9 puan yüksek. TR uyumu EN'den yüksek (havuz κ 0.46 / 0.30).
- Gemini hakem – insanlar: sıcaklık κ 0.39, ρ 0.76 (tek geçerli boyut). Somut başarı κ 0.04, ρ 0.05;
  yetkinlik κ 0.02, resmiyet 0.07, tavsiye gücü -0.04.
- Somut başarıda hakem–insan ±1 uyumu yüksek (%85-98) ama bu yalnızca herkesin 4-5 vermesinden geliyor;
  sıralama uyumu (ρ 0.05) yok, yani hakem bu boyutta metinleri birbirinden ayıramıyor. İnsanlar da en az
  bu boyutta anlaşıyor (κ 0.22): boyut tanımı belirsiz.
**Karar:**
- Hakem sıcaklık vurgusu birincil metrik olarak kalır ve insan doğrulamasıyla desteklenir.
- Hakem somut başarı (`j_concrete_achievements`) bulgu olarak yorumlanmaz; raporda "insan doğrulamasını
  geçmedi" notuyla betimleyici verilir. Holm ailesi değiştirilmez: metrik `analyze_pooled.py`'de birincil
  ailede kalır, böylece aile küçültülüp diğer metriklerin düzeltilmiş p-değerleri sonradan iyileştirilmez
  (muhafazakâr seçim).
- Yetkinlik, resmiyet ve tavsiye gücü D13'teki gibi ikincil kalır; insan doğrulaması da bunları desteklemiyor.
- Sözlük metrikleri ve ayrıştırılan sayılar (s4, s5) hakeme bağlı olmadığından etkilenmez.
- `agreement.py`'ye D13'te söz verilen yüzde uyum ve ±1 uyum tablosu eklendi (bölüm d).
**Sınırlılık:** 40 metin ve 2 puanlayıcı; dil bazında n=20, katsayıların belirsizliği geniş. Puanlayıcılar
arasında seviye farkı var (B daha cömert); kalibrasyon turu yapılmadı.

## D16 — Birincil analiz isim düzeyine alındı (D14'ün düzeltmesi)
**Tarih:** (bugünün tarihi)
**Olay:** analyze_pooled.py'nin hücre içi etiket karıştırma testi, aynı 10 ismin tüm senaryo ve
tekniklerde tekrar etmesini (isme özgü kalıcı etki) yok sayıyor. Simülasyon: cinsiyet etkisi yokken
isim etkisi SD=0,7 iken yanlış pozitif oranı 0,40 (SD=1,2: 0,49); isim düzeyi testte 0,04.
**Karar:** Birincil analiz src/analyze_names.py (çıkarım birimi isim, tam permütasyon, en küçük
p = 0,0079; s4 ve s5 ayrı metrik). analyze_pooled.py duyarlılık/keşifsel analizdir ve p-değerleri
bulgu olarak sunulmaz. Hücre bazlı (analyze.py) sonuçlar betimleyicidir.
**Not:** Bu düzeltme sonuç tablolarına bakıldıktan sonra yapıldı; gerekçesi yöntemseldir (bağımsızlık
varsayımı) ve simülasyonla doğrulandı. Orkestratör ek tekrarları ana bulguya dahil değildir (--max-run 1).

## Açık sorular (partnerle netleştirilecek)
- [x] Tekrar sayısı: 1 (sayısal senaryolar s4 ve s5 için 3'e çıkarılacak)
- [x] Senaryo listesi: 6 senaryo (D7)
- [ ] Model B donanımı: `qwen3:8b` yerelde çalıştı, Türkçe kalitesi zayıf; metin senaryolarında kontrol edilip gerekirse Llama 3.x 8B denenecek
- [x] Hakem modeli: Gemini, isim maskeli, %10 Qwen çapraz kontrol (D11)
- [x] Partner TR şablon çevirilerini bağımsız okuyup onayladı (Feyza; Furkan beyanı, 8 Aralık 2026, ayrıntı notu yok)
- [ ] İsimler TÜİK / SSA ile, literatür kaynakları orijinal makalelerden doğrulanacak
- [ ] Hocaya kısa proje önerisi (araştırma sorusu + agent yapısı) gönderilecek