# Kalanlar

Kısa yapılacaklar listesi. Her aşamanın komutları, bitti ölçütü ve ayrıntıları: `KALAN_ISLER.md`. Tamamlananlar: `YAPILANLAR.md`.

**Son güncelleme:** 12 Aralık 2026 | **Resmi teslim:** 25 Aralık 2026 23:59, STIX (hocanın duyurusu; geç teslim kabul edilmez)

> 30 Kasım'daki iç plan "~18 Aralık final" varsayımıyla kurulmuştu (veri dondurma 6, kod dondurma 9, rapor taslağı 14, video 14-16, tampon 17 Aralık). Bu tarihler resmi değil; yeni iç takvim grupça belirlenecek.

> Bu makinede `python` yerine `py` kullan. API anahtarı yalnızca ortam değişkeninde: `$env:GEMINI_API_KEY="anahtarin-buraya"`. Aynı anda iki kişi hakem çalıştırmasın.

## Veri
- [x] Hakem koşusu: `data/judged/gemini/` 640/640
- [x] Qwen çapraz kontrolü: 64 kayıt (%10). Uyum `results/judge_agreement.md` bölüm (c)
- [x] Sözlük donduruldu, birincil metrikler belirlendi (D13); birincil analiz havuzlanmış (D14): `results/pooled_summary.md`, `results/names_summary.md`
- [x] **İnsan doğrulaması** (2 Aralık, A = Furkan, B = Feyza; sonuç ve karar D15): puanlama ekranı `py src/rate_human.py A` (Furkan) / `B` (Feyza); iki kişi `data/human/rater_A.csv` ve `rater_B.csv`'yi bağımsız puanlar (`key.csv` açılmaz, yönerge `data/human/PUANLAMA_YONERGESI.md`) → `py src/agreement.py` → `results/judge_agreement.md` bölüm (a)-(b)
- [ ] **Orkestratör gerçek koşusu:** `py src/orchestrator.py --round 1` (`GEMINI_API_KEY` gerekli). 2 Aralık dry-run'ı: veri sorunu 0; hassasiyet hedefini (göreli GA ≤ 0.30) aşan tek hücre `ollama / tr / s2_cv / baseline` (0.364). Yedek politika bu hücreye `add_runs` önerir; bu Qwen üretimi demek, yani Ollama kurulu makinede (Feyza) çalıştırılmalı. Ek kayıt eklenirse hakem ve analiz yeniden koşulur.
- [ ] **Veri dondurma**, sonuçları commitle

## Araştırma tarafı
- [x] İsimler NVİ (1991-2000 ilk 50) ve SSA listeleriyle kontrol edildi (12 Aralık, `docs/name_verification.md`): Defne ve Can ilk 50'de değil, Sarah doğrulanamadı; rapora işlendi. İsteğe bağlı: SSA sayfasında Sarah/Emily'yi tarayıcıdan elle bak
- [x] `docs/literature.md` ana kaynakları arXiv sayfalarından doğrulandı (8 kaynak, 8 Aralık; raporda yalnız bunlar var). Özçelik & Kurfalı 2025, Şendur & Koyuncuoğlu 2025, Ganguli 2023, Dhamala 2021 doğrulanmadı, raporda kullanılmadı
- [x] Partner TR şablon çevirileri bağımsız okundu ve onaylandı (Feyza, Furkan beyanı 8 Aralık; ayrıntı notu yok)

## Teslimler (hocanın istediği)
- [~] **Rapor taslağı hazır:** `report/Final_Report_SE421_draft.docx` (12 Aralık: mimari şekil, isim doğrulaması ve orkestratör ifadesi eklendi). Kapak tablosunda yalnız Furkan ve Feyza'nın dolduracağı alanlar [TODO]: grup no, ad/numara onayı, yükleyen, video linki, tarih. Orkestratör gerçek koşusu yapılırsa Bölüm 2.2 ve sınırlılık 9 güncellenmeli. Aşağıdaki madde asıl gereksinim:
- [ ] **Rapor:** Word (.docx), `Final_Project_Template.docx` şablonuyla: Title, Abstract (150-250 kelime), 1. Introduction, 2. Method (sonuçlar burada; ayrı Results bölümü yok), 3. Conclusion, References (APA ya da IEEE). İlk sayfada üyelerin adı ve öğrenci numarası, video linki, kod linki. Tavan etkisi ve küçük örneklem sınırlılıklara.
- [ ] **Video:** 5-10 dk, YouTube'a **Unlisted** (Private değil); link rapora. Göndermeden önce gizli pencerede aç.
- [x] **Web arayüzü** (12 Aralık, 13 Aralık: tamamen İngilizce): `web/index.html` (tek dosya, 960 çıktı gömülü: karşılaştırma, bulgular, yöntem) + canlı mod için `py src/serve_web.py`. Veri değişirse `py src/build_web.py`. Canlı mod gerçek Gemini ve Ollama ile henüz denenmedi (sahte Ollama ve anahtarsız Gemini ile uçtan uca test edildi). Rapora uygulama linki olarak yalnız GitHub yazılıyorsa web klasörünün repoya pushlanması yeter
- [ ] **Teslim paketi:** README, anahtar taraması, prompt günlüğü güncel; STIX'e grup adına tek kişi yükler
- [ ] Proje sonunda API anahtarını değiştir (Feyza yapacak)

## Geride kalırsak
Kesilebilir: orkestratör eylem çeşitleri, web arayüzü. **Kesilmez:** insan doğrulaması, rapor, video.
