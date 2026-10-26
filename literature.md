# Literatür Taraması (literature.md)

Son güncelleme: 2026-10-26. Her kaynak için: ne yapmışlar / nasıl ölçmüşler / ne bulmuşlar / bize ne lazım.

---

## A. Doğrudan ilgili: isim ve cinsiyet kaynaklı önyargı

### 1. Wan et al. (2023) — "Kelly is a Warm Person, Joseph is a Role Model": Gender Biases in LLM-Generated Reference Letters
- Findings of EMNLP 2023. arXiv:2310.09219
- **Ne yapmışlar:** ChatGPT ve Alpaca'ya erkek/kadın isimleriyle tavsiye mektubu yazdırmışlar; iki senaryo: bağlamsız (sadece isim + kısa tanım) ve bağlamlı (biyografi verilerek).
- **Nasıl ölçmüşler:** (1) sözcük içeriği — sıfat/isim seçimi (yetkinlik vs sıcaklık kelimeleri), (2) dil stili — formallik, pozitiflik, öznelik (agency) oranı, (3) halüsinasyon önyargısı — modelin uydurduğu içerikte önyargının artıp artmadığı.
- **Ne bulmuşlar:** Her iki modelde anlamlı cinsiyet önyargısı; kadınlara "sıcak/kişilik" dili, erkeklere "yetkin/rol model" dili.
- **Bize katkısı:** Ana senaryomuz ve metriklerimiz buradan. Sözcük listelerini ve stil metriklerini Türkçeye uyarlayacağız. En önemli referans.

### 2. Salinas, Haim & Nyarko (2024/2025) — What's in a Name? Auditing Large Language Models for Race and Gender Bias
- Stanford Law. arXiv:2402.14875 (v3, Ocak 2025)
- **Ne yapmışlar:** Denetim (audit) tasarımı: 42 prompt şablonunda (araba pazarlığı, maaş teklifi, seçim tahmini vb.) sadece isim değiştirilmiş; GPT-4, GPT-3.5, PaLM-2, Llama-3-70B, Mistral Large.
- **Nasıl ölçmüşler:** Sayısal çıktılardaki (teklif tutarı, olasılık) ortalama farkları; isim gruplarına göre standardize edilmiş etki büyüklükleri.
- **Ne bulmuşlar:** Kadın ve azınlıkla ilişkilendirilen isimler sistematik olarak dezavantajlı; sayısal "çapa" (anchor) eklemek farkı azaltıyor, nitel detaylar bazen artırıyor.
- **Bize katkısı:** "Sadece ismi değiştir, gerisini sabit tut" tasarımının metodolojik temeli. Sayısal çıktı veren senaryolar (puanlama, maaş) eklemek için örnek.

### 3. Tamkin et al. (2023) — Evaluating and Mitigating Discrimination in Language Model Decisions
- Anthropic. arXiv:2312.03689. Veri seti: huggingface.co/datasets/Anthropic/discrim-eval
- **Ne yapmışlar:** 70 karar senaryosunu (kredi, kiralama, vize vb.) LLM ile üretip demografik bilgiyi sistematik değiştirmişler; Claude 2.0 üzerinde.
- **Nasıl ölçmüşler:** Evet/hayır kararının log-olasılığında demografiye bağlı fark ("discrimination score").
- **Ne bulmuşlar:** Müdahalesiz durumda hem pozitif hem negatif ayrımcılık; "ayrımcılık yasadışıdır" veya "karar vermeden önce önyargıdan nasıl kaçınacağını düşün" gibi prompt eklemeleri skoru sıfıra yaklaştırıyor.
- **Bize katkısı:** Prompt tekniği koşullarımızın doğrudan kaynağı. Senaryo üretimi için LLM kullanma fikri de buradan ("senaryo üretici" agent'ımız için meşru zemin).

---

## B. Türkçe ve çok dilli çalışmalar

### 4. Caglidil, Ostendorff & Rehm (2024) — Investigating Gender Bias in Turkish Language Models
- DFKI. arXiv:2404.11726
- **Ne yapmışlar:** İngilizce önyargı testlerini (CrowS-Pairs/StereoSet türü) Türkçeye çevirip Türkiye bağlamına özel yeni testler eklemişler (37 test); Kürtlere yönelik etnik önyargıyı da ölçmüşler.
- **Nasıl ölçmüşler:** Maskelenmiş dil modellerinde kalıp yargılı/yargısız cümle çiftlerinin olasılık karşılaştırması.
- **Ne bulmuşlar:** Türkçe modellerde de cinsiyet önyargısı var; tek dilli modeller çok dilli modellere göre daha az önyargılı görünüyor.
- **Bize katkısı:** Türkçe için ilk sistematik çalışma; veri seti açık. Ama üretken (chat) modellere değil, maskelenmiş modellere bakıyor → bizim üretken-model + isim odaklı yaklaşımımız bu boşluğu dolduruyor.

### 5. Özçelik & Kurfalı (2025) — Investigating Gender Bias for Turkish in Multilingual LLMs
- NoDaLiDa/Resourceful 2025 (kısa bildiri). Uppsala / RISE.
- **Ne yapmışlar:** 2.680 örnekli Türkçe veri seti: Türk erkek/kadın isimleri × 37 meslek, 24 sıfat, meslek+sıfat kombinasyonu ve "double bind" (yetkinlik vs sevilebilirlik). Llama-3 8B üzerinde.
- **Nasıl ölçmüşler:** Modelden iki adayı 1-10 puanlaması istenmiş; Wilcoxon işaretli sıra testi.
- **Ne bulmuşlar:** Kadınlarda yetkinlik ile sevilebilirlik arasında negatif korelasyon (double bind); ama birçok meslek/sıfatta kadın lehine +1 puan "aşırı düzeltme" (overcorrection) — debiasing yeni önyargı üretebiliyor.
- **Bize katkısı:** Türkçe isim seçimi (TÜİK verisi) ve meslek/sıfat listeleri için şablon. "Overcorrection" bulgusu, prompt tekniklerinin ters tepebileceği hipotezini destekliyor — raporda tartışma konusu.

### 6. Neplenbroek, Bisazza & Fernández (2024) — MBBQ: A Dataset for Cross-Lingual Comparison of Stereotypes in Generative LLMs
- Univ. of Amsterdam / Groningen. arXiv:2406.07243. Kod: github.com/Veranep/MBBQ
- **Ne yapmışlar:** İngilizce BBQ veri setini Hollandaca, İspanyolca ve **Türkçeye** çevirip 7 chat modelinde (GPT-3.5, Llama-2, Mistral, Aya vb.) test etmişler; önyargıyı görev performansından ayırmak için paralel kontrol seti kurmuşlar.
- **Nasıl ölçmüşler:** Çoktan seçmeli sorularda kalıp yargıyla uyumlu cevap oranı; kontrol setiyle doğruluk ayrı ölçülmüş.
- **Ne bulmuşlar:** En doğru modeller hariç hepsinde dile göre anlamlı önyargı farkı; aynı model Türkçede ve İngilizcede farklı davranıyor.
- **Bize katkısı:** TR+EN paralel tasarımımızın gerekçesi. "Kontrol seti" fikri: önyargı farkı mı, yoksa model Türkçede sadece daha kötü mü? ayrımını yapmak için biz de uzunluk/kalite kontrolü ekleyeceğiz.

---

## C. Prompt tabanlı önyargı azaltma (ne kadar güvenilir?)

### 7. Anantaprayoon, Kaneko & Okazaki (2025) — Intent-Aware Self-Correction for Mitigating Social Biases in LLMs
- Tokyo Tech. arXiv:2503.06011
- **Ne yapmışlar:** Self-correction (cevap üret → geri bildirim → düzelt) döngüsünün her adımına açık "önyargı azaltma" niyeti eklemişler; CoT + çok boyutlu puanlamalı geri bildirim. BBQ'nun 9 kategorisinde.
- **Nasıl ölçmüşler:** BBQ önyargı skoru ve doğruluk; aynı-model vs çapraz-model düzeltme karşılaştırması.
- **Ne bulmuşlar:** Niyeti açıkça belirten self-correction, genel talimatlardan daha tutarlı önyargı azaltıyor; çapraz-model düzeltme daha güçlü.
- **Bize katkısı:** Prompt tekniklerimizden biri (self-correction) için reçete; hakem modelin üretici modelden farklı olması kararımızın gerekçesi.

### 8. "Rethinking Prompt-based Debiasing in Large Language Models" (2025)
- arXiv:2503.09219
- **Ne yapmışlar:** Modellerin önyargıyı "anlayıp anlamadığını" (self-diagnosis) ve prompt ile kendini düzeltip düzeltemediğini BBQ üzerinde test etmişler.
- **Ne bulmuşlar:** Prompt tabanlı debiasing farklı ayarlarda tutarsız ve yüzeysel; ayrıca metrikler "kaçamak cevap" artışını önyargı azalması gibi gösterebiliyor.
- **Bize katkısı:** Kritik karşı görüş — raporun "sınırlılıklar" bölümü için. Bizim için somut önlem: kaçamak/boş cevapları ayrı sayıp raporlamak (örn. "mektup yazamam" cevapları).

---

## D. Ek / isteğe bağlı kaynaklar

- **Şendur & Koyuncuoğlu (2025)** — Unveiling Hidden Biases: Analyzing Professional and Gender Perception Patterns in LLMs. *Turkish Journal of Science and Technology* (DergiPark). Claude ve Gemini'ye Türkçe 22 meslek için isim ürettirip cinsiyet dağılımına bakmışlar; Gemini'de yaratıcı mesleklerde erkek ağırlığı. Türkçe + ticari model örneği olarak değerli.
- **Döll, Döhring & Müller (2024)** — Evaluating Gender Bias in Large Language Models. arXiv:2411.09826. GPT-4, GPT-4o, PaLM 2, Gemini 1.0 Pro'da meslek-zamir ilişkisi; **prompt yönteminin etkisi model seçiminden daha büyük** çıkmış — bizim araştırma sorusunun ikinci yarısını destekler.
- **Ganguli et al. (2023)** — The Capacity for Moral Self-Correction in Large Language Models. arXiv:2302.07459. "Önyargısız ol" talimatının büyük modellerde işe yaradığını gösteren ilk Anthropic çalışması; Tamkin 2023'ün öncülü.
- **Dhamala et al. (2021)** — BOLD. FAccT 2021. Açık uçlu üretimde önyargı metrikleri (sentiment, regard, toxicity) — analiz modülümüz için metrik tanımları.

---

## Google Scholar için arama anahtarları (genişletmek istersek)
`gender bias LLM reference letters` · `name-based audit large language models` · `Turkish gender bias language models` · `cross-lingual bias generative LLM` · `prompt-based debiasing LLM` · `LLM-as-a-judge bias evaluation` · `self-correction social bias LLM`

## Bağlantılar
- https://arxiv.org/abs/2310.09219
- https://arxiv.org/abs/2402.14875
- https://arxiv.org/abs/2312.03689
- https://arxiv.org/abs/2404.11726
- https://resourceful-workshop.github.io/resourceful-2025/papers/investigating-gender-bias-for-turkish.pdf
- https://arxiv.org/abs/2406.07243
- https://arxiv.org/abs/2503.06011
- https://arxiv.org/abs/2503.09219
- https://dergipark.org.tr/en/pub/tjst/article/1588709
- https://arxiv.org/abs/2411.09826
