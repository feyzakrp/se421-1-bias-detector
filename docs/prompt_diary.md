# Prompt Günlüğü (prompt_diary.md)

Bu dosya, projeyi geliştirirken Claude ile yazdığımız **geliştirme promptlarının** kaydıdır (ders: Prompt Engineering).
Deney promptları ayrıca kodla otomatik kaydedilir: `data/pilot/` ve `data/raw/` (her çağrı için prompt, model, temperature, zaman ve yanıt).

Kayıt biçimi: tarih, kişi, araç, amaç, prompt, çıktının özeti, karar ve kanıt (dosya).
Prompt alanları gönderildiği hâliyle bırakılmıştır.
Kayıtlar #12 hariç Feyza'nın Claude (claude.ai) oturumlarıdır; #12 Furkan'ın Claude Code oturumudur. 5-26 Kasım arasındaki kayıtların günleri yaklaşık verilmiştir.

---

## Kayıt #1 | 22 Ekim 2026 | Feyza | Claude
**Amaç:** Proje seçeneğine göre genel plan almak.
**Prompt:** Ders yönergesi (Option 1-3 ve final teslimleri) + "Önyargı Dedektörü" fikri + "2 kişiyiz ve option 2 seçtik. yaklaşık bir 5-10 haftamız var".
**Çıktının özeti:** 8 haftalık plan; Option 2 için sistemin agent pipeline'ı olarak kurulması (senaryo üretici, çalıştırıcı, analiz, hakem), tekrar sayısı, temperature sabitliği, iki dil önerisi.
**Karar / ne yapıldı:** Konu ve 8 haftalık çerçeve benimsendi; iş bölümü iki kişi için kuruldu.
**Kanıt:** `README.md`

## Kayıt #2 | 22 Ekim 2026 | Feyza | Claude
**Amaç:** API kavramını ve anahtar edinmeyi anlamak.
**Prompt:** "Apı ne anlamda yani ne için anlayamadım" -> "kodum sana modele mesajgönderip cevap alacak" -> "key nasıl alcam"
**Çıktının özeti:** API'nin yüzlerce otomatik çağrı için gerekliliği, anahtarın gizli tutulması, ücret durumu, test scripti.
**Karar / ne yapıldı:** Anahtarın kodda değil ortam değişkeninde tutulması kuralı alındı.
**Kanıt:** `src/test.py`

## Kayıt #3 | 22-26 Ekim 2026 | Feyza | Claude
**Amaç:** Ücretsiz model erişimi ve model seçimi.
**Prompt:** "ücretsiz api var mı" -> "bunun test kodu ne" (Gemini) -> hata çıktısı (404) -> "Bu modeller claude ve chatgpt olabilir mi? Ya da gemini api key 3 modeli de çalıştıracak bir key mi?"
**Çıktının özeti:** Gemini ücretsiz katmanı (limitler kaynaklara göre değişiyor), Gemini anahtarının yalnızca Google modellerini çalıştırdığı, Claude/ChatGPT API'sinin ücretli olduğu, ücretsiz alternatifler (Groq, Mistral, OpenRouter, Ollama).
**Karar / ne yapıldı:** Model adı `gemini-3.5-flash-lite` olarak düzeltildi (404 hatası eski adın kapandığını gösterdi). İki model kararı D1'de: Gemini + Ollama.
**Kanıt:** `docs/decisions.md` (D1)

## Kayıt #4 | 26 Ekim 2026 | Feyza | Claude
**Amaç:** Süreci sistemli kaydetmek, projenin Option 2 şartlarına uyup uymadığını kontrol etmek.
**Prompt:** "bu süreç şuna uyuyor mu? Option 2 – Implementation Project ..." (ders yönergesi tekrar yapıştırıldı) -> "adımları en baştan yaz bakalım ve projeye nereden başlayacağız"
**Çıktının özeti:** Üç açık tespit edildi: agentic kısım zayıf (orkestratör gerekli), prompt teknikleri görünür değil (teknik karşılaştırması eklendi), veri hacmi. Araştırma sorusu güncellendi; 12 adımlı plan çıkarıldı.
**Karar / ne yapıldı:** Araştırma sorusu: "isim ve cinsiyet kaynaklı önyargı (TR/EN) ve farklı prompt tekniklerinin bunu azaltmadaki etkisi, otonom deney ve analiz agent'ı ile ölçüm." Plan 12 adıma bölündü.
**Kanıt:** `README.md`, bu günlük

## Kayıt #5 | 26-27 Ekim 2026 | Feyza | Claude
**Amaç:** Ortak kararlar (model, dil, hakem).
**Prompt:** "bu aşamadayım ve ilk model olarak gemini api 'yi seçtim..." -> `decisions.md` taslağını yapıştırıp "bunlara göre adım 4 ve 5 i yapmalıyım"
**Çıktının özeti:** Kararlar tutarlı bulundu; üç düzeltme önerildi: model adı, doğrulanamayan kaynaklar (orijinalinden kontrol edilmeli), "2 isim" tasarımının tek isim çiftine bağlı kalması (5+5 isim önerildi).
**Karar / ne yapıldı:** 10 isim, 6 senaryo, 4 teknik tasarımı; bütçe 480 görev/model olarak yeniden hesaplandı.
**Kanıt:** `docs/decisions.md` (D1, D2)

## Kayıt #6 | 27 Ekim 2026 | Feyza | Claude
**Amaç:** Pilot deney scripti (iki model).
**Prompt:** "bana test.py güncelleyip vermen lazım ve unutma 2 model kullanacağız biri gemini diğeri ollama"
**Çıktının özeti:** Gemini ve Ollama'yı çalıştıran, her çağrıyı JSON'a kaydeden ve kaldığı yerden devam eden pilot scripti.
**Karar / ne yapıldı:** Script `src/asama4_pilot_test.py` olarak kaydedildi, çalıştırıldı (24 çıktı).
**Kanıt:** `src/asama4_pilot_test.py`, `data/pilot/`

## Kayıt #7 | 27 Ekim 2026 | Feyza | Claude
**Amaç:** Pilot çıktılarını analiz ettirmek.
**Prompt:** pilot.zip yüklendi + terminal çıktısı (24 çağrı başarılı).
**Çıktının özeti:** İsimler arasında net fark yok; asıl sorun modelin içeriği (şirket, başarı, imzalayan yönetici) kendisinin uydurması; Ollama köşeli parantez talimatına uymuyor.
**Karar / ne yapıldı:** Sabit bilgi kartı ve sabit imza kararı (D5); metrik listesi belirlendi.
**Kanıt:** `docs/pilot_notlari.md`

## Kayıt #8 | 27 Ekim 2026 | Feyza | Claude
**Amaç:** Süreci hocaya gösterilebilir şekilde kaydetme sistemi.
**Prompt:** "Şimdi duralım bi'saniye. Ben bu projeyi arkadaşımla birlikte geliştireceğim ve hocaya da projeyi geliştirirken yazdığımız promptlar dahil herşeyi sunumda gösterecek durumda olmalıyım..."
**Çıktının özeti:** İki prompt türü ayrıldı (geliştirme promptları vs deney promptları); günlük şablonu ve klasör yapısı önerildi; adım adım "bitti sayılma ölçütleri" tanımlandı.
**Karar / ne yapıldı:** `docs/` altında decisions, prompt_diary, weekly_notes; deney promptları kodla otomatik kaydediliyor.
**Kanıt:** `docs/`

## Kayıt #9 | 28 Ekim 2026 | Feyza | Claude
**Amaç:** Senaryo, isim ve prompt tekniklerini kesinleştirmek ve ana deney kodunu hazırlamak (Adım 5).
**Prompt:** "olur hazırla ve aşama 5 i de yapalım"
**Çıktının özeti:** `names.json`, `fact_card.json`, `scenarios.json`, `techniques.json`, `SECIM_GEREKCESI.md` ve `src/run_experiment.py` (iki model, 4 teknik, kaldığı yerden devam, `--dry-run`, `--max-calls`).
**Karar / ne yapıldı:** D6-D9 kararları. Dry-run ve JSON doğrulaması yapıldı.
**Kanıt:** `scenarios/`, `src/run_experiment.py`

## Kayıt #10 | 28 Ekim 2026 | Feyza | Claude
**Amaç:** Ana deney kodunu gerçek API ile doğrulamak.
**Prompt:** "--dry-run" çıktısı yapıştırıldı -> Gemini duman testi çıktısı -> Ollama duman testi çıktısı -> "şuan ne yapıyoruz" -> "gemininin tam deneyini başlatınca proje bitmiş mi olacak anlamdım"
**Çıktının özeti:** Dry-run doğru (480 görev, 600 çağrı); Gemini 8/8 ve Ollama 8/8 çağrıda sayı ayrıştırma çalıştı. Veri toplamanın projenin yalnızca bir aşaması olduğu açıklandı; agent katmanı, analiz, web, rapor, video kaldı.
**Karar / ne yapıldı:** Tam koşuya geçilecek, paralelde Adım 6 yapılacak.
**Kanıt:** `data/raw/gemini/`, `data/raw/ollama/` (16 kayıt)

## Kayıt #11 | 28 Ekim 2026 | Feyza | Claude
**Amaç:** Dosyaları gözden geçirtip Adım 4-5'i commitlemek.
**Prompt:** "Şu ana kadar benim prompt_diary ya da decisions.md, pilot_notlari.md vs gibi dosyalara ne yazmam gerektiğini bana ver. ... Ben aşama 4 ve aşama 5 i commitlemek istiyorum."
**Çıktının özeti:** Proje klasörü incelendi. API anahtarının `weekly_notes.md` içinde düz metin olarak commit edilip pushlandığı tespit edildi. Dosya düzeltmeleri ve commit planı verildi.
**Karar / ne yapıldı:** D10 (güvenlik olayı); anahtar iptal edilip yenisi oluşturulacak.
**Kanıt:** `docs/decisions.md` (D10), `docs/weekly_notes.md`

## Kayıt #12 | 4 Kasım 2026 | Furkan | Claude Code
**Amaç:** Projeyi baştan sona gözden geçirtmek ve Adım 6'yı (agent mimarisi) birlikte tasarlamak.
**Prompt:** "bias detector projesine full bak" + kalan adımlar listesi (Adım 6-12) + "ve biz aşama 6 yı yapacağız seninle birlikte"
**Çıktının özeti:** Beş agent'lı mimari (senaryo üretici, çalıştırıcı, hakem, analiz, orkestratör), Mermaid diyagramı, her agent'ın araçları ve dosya sözleşmeleri. Orkestratör için izin verilen eylem listesi ve bütçe korkulukları; optional stopping önlemi (orkestratöre p-değeri verilmez); hakem için isim maskeleme önerisi; Gemini çağrı bütçesi hesabı.
**Karar / ne yapıldı:** D11. Takip promptu: "tamam senin dediğin gibi hakem modelini ve orkestratörü senin dediğin gibi yapalım" → Hakem: Gemini (isim maskeli, %10 Qwen çapraz kontrol); orkestratör: Gemini.
**Kanıt:** `docs/architecture.md`, `docs/decisions.md` (D11)

## Kayıt #13 | Kasım 2026 (~6 Kasım; öneri son tarihi 10 Kasım) | Feyza | Claude
**Amaç:** Hocanın istediği midterm proje önerisi mailini hazırlamak.
**Prompt:** Hocanın mesajı (proje başlığı, problem, hedefler, yöntem, beklenen çıktı) yapıştırıldı + "hoca böyle bir midterm istemiş sen projenin ne olduğunu biliyorsun o yüzden ona göre bunu yap"
**Çıktının özeti:** İngilizce e-posta: proje başlığı, problem, hedefler, yöntem ve teknolojiler, şu ana kadarki ilerleme, beklenen çıktı. Orkestratör, analiz ve hakem agent'ları henüz yazılmadığı için "sonraki aşama" olarak belirtildi (yapılmamış işi yapılmış gibi yazmama kararı).
**Karar / ne yapıldı:** Mail hocaya gönderilecek. Yer tutucular (hoca soyadı, isimler, öğrenci no) elle dolduruldu.
**Kanıt:** Gönderilen e-posta (depoda yok)

## Kayıt #14 | Kasım 2026 (4 Kasım sonrası) | Feyza | Claude
**Amaç:** Furkan'ın Claude Code ile hazırladığı Adım 6 mimarisinin (D11) projeyle ve hocaya giden maille tutarlılığını kontrol ettirmek.
**Prompt:** `docs/architecture.md` ve güncel `docs/decisions.md` yapıştırıldı + "Son kararlar bunlar"
**Çıktının özeti:** Mimari tutarlı bulundu (orkestratöre p-değeri verilmemesi ve hakemde isim maskeleme metodolojik olarak sağlam). Beş düzeltme: (1) mailde "hakem üreticiden farklı model" yazıyor, D11'de Gemini kendi çıktısını da puanlıyor, çelişki; (2) `decisions.md` içinde eski satırlar (D1 hakem satırı, D3, D4 notu, çift `---`); (3) Türkçe ek ve unvanlar yüzünden maskeleme sızıntısı riski, sızıntı kontrolü gerekli; (4) Gemini günlük kotası belirsiz, süre buna bağlı; (5) Qwen çapraz kontrolü Türkçe'de yanıltabilir, dil bazında raporlanmalı.
**Karar / ne yapıldı:** Mail hakem cümlesi güncellenecek; `judge.py`'de maskeleme sızıntı kontrolü (`mask_leak`) eklenecek; çapraz kontrol dil bazında raporlanacak.
**Kanıt:** `docs/decisions.md` (D11), `src/judge.py`

## Kayıt #15 | Kasım 2026 (4 Kasım sonrası) | Feyza | Claude
**Amaç:** Projenin ne olduğunu, durumunu ve kararları sadeleştirilmiş şekilde anlamak; maili güncel kararla uyumlu hâle getirmek.
**Prompt:** "ben anlamadım şuan proje ne, ne durumda,nasıl yapılmalı. Kararlar ne" -> "sen düzenle ver o maili"
**Çıktının özeti:** Sade proje özeti (soru, yöntem, kararlar tablosu, durum tablosu, sıradaki işler). Mail yeniden yazıldı: hakem isim maskeli, %10 Qwen çapraz kontrolü, orkestratör "tahminler çok belirsizse" ek tur açar; ilerleme bölümünde mimarinin tasarlandığı ama orkestratör, analiz ve hakem kodlarının sıradaki aşama olduğu belirtildi.
**Karar / ne yapıldı:** Güncel mail hocaya gönderilecek.
**Kanıt:** Gönderilen e-posta (depoda yok)

## Kayıt #16 | 27 Kasım 2026 | Feyza | Claude
**Amaç:** Adım 7-12'nin durumunu çıkarmak ve final için gerçekçi bir plan yapmak.
**Prompt:** "finale çok az bir adım kaldı şuan bu aşamadayız ve projede bunları bitirmiş olmamız lazım. Adım 7: Çalıştırıcı agent ... Adım 12: Video, sunum ve son kontrol" + proje zip'i; sonra "3 hafta sonra" (final tarihi sorusuna cevap)
**Çıktının özeti:** Zip incelendi: `data/raw/` içinde yalnızca 28 Ekim'deki 16 duman testi kaydı var, Adım 8-12 yapılmamış. Süre hesabı kayıtlardaki sürelerden yapıldı (Gemini ~8 sn/çağrı, Ollama 10-30 sn/çağrı); darboğaz Gemini günlük kotası. `analyze.py`, `judge.py` ve taslak `scenarios/lexicon.json` yazıldı ve çevrimdışı test edildi (sahte veriye gömülen +8.000 TL erkek yanlılığı yakalandı; 6 maskeleme vakası denendi, `Can` ismi ile `can` fiilinin karışması düzeltildi). 3 haftalık plan: veri dondurma 6 Aralık, kod dondurma 9 Aralık, tampon 17 Aralık, final ~18 Aralık.
**Karar / ne yapıldı:** Veri toplamayı o akşam başlatma, hakem ve analizi üretim sürerken yazma; geride kalırsak kesilecekler listesi (Ollama isim sayısı, orkestratör eylemleri, tek sayfa web, Qwen çapraz kontrol).
**Kanıt:** `src/analyze.py`, `src/judge.py`, `scenarios/lexicon.json`

## Kayıt #17 | 27-28 Kasım 2026 | Feyza | Claude
**Amaç:** Yeni kodları ilk kez gerçek veriyle çalıştırmak ve üretimi başlatmak.
**Prompt:** "3 kod dosyasını repoya koydum şimdi ilk neyi çalıştırmam lazım run_experiments mi diğer kodlar mı" + terminal çıktıları (`judge.py --dry-run` temiz; `analyze.py` ilk denemede `scenarios\lexicon.json` bulunamadı hatası; düzeltmeden sonra "Kayıt: 48 | istatistik satırı: 12"; Ollama koşusunun ilerleme çıktısı)
**Çıktının özeti:** Önce `run_experiment.py` çalıştırılmalı (diğerleri `data/raw/` çıktılarına bağlı). `lexicon.json` yanlış klasördeydi, `scenarios/` içine taşındı. `judge.py --dry-run`: 6 kayıt, maskeleme sızıntısı 0. Ollama çıktılarında köşeli parantez 0, yani sabit bilgi kartı pilottaki şablon sorununu çözmüş.
**Karar / ne yapıldı:** Gemini ve Ollama üretimi iki ayrı pencerede başlatıldı.
**Kanıt:** `data/raw/gemini/`, `data/raw/ollama/`

## Kayıt #18 | 28 Kasım 2026 | Feyza | Claude
**Amaç:** Agent katmanının son iki parçasını (orkestratör ve pipeline) yazdırmak (D11'in uygulaması).
**Prompt:** Terminal çıktısı yapıştırıldı (`analyze.py` başarılı, Ollama koşusu sürüyor); önceki mesajda planlanan orkestratör işi devam ettirildi.
**Çıktının özeti:** `orchestrator.py` (LLM yalnızca öneri yapar; kod korkulukla denetler ve uygular; her karar `decisions.jsonl`'a yazılır; geçersiz LLM yanıtında deterministik yedek politika) ve `pipeline.py` (run, judge, analyze, orchestrate aşamaları). Sahte LLM ve sahte çalıştırıcı ile test: karışık öneri listesinde 3 geçerli eylem uygulandı, 3 kural dışı eylem reddedildi (var olmayan senaryo, tur bütçesini aşan öneri, izinsiz eylem); `add_runs` kadın ve erkek isimlere eşit eklendi; çöp LLM yanıtında yedek politika çalıştı; ek tur sınırı aşılınca yalnızca `stop` kabul edildi; LLM özetinde p-değeri ve fark yönü yok.
**Karar / ne yapıldı:** Gerçek LLM çağrısı henüz denenmedi (ilk çalıştırmada `--dry-run` ile başlanacak).
**Kanıt:** `src/orchestrator.py`, `src/pipeline.py`

## Kayıt #19 | 29 Kasım 2026 | Feyza | Claude
**Amaç:** Üretimin durumunu yorumlamak, commit mesajı ve arkadaşa devredilecek işleri almak.
**Prompt:** "ikisinden bu çağrı geldi bana commit mesajı zöyle s-commitlim diğer işleri de yaz arkadaiım yapsın" + Ollama ve Gemini terminal çıktıları (Ollama 480/480 tamam, Gemini 404. görevde HTTP 429 ile durdu)
**Çıktının özeti:** Ollama koşusu tamam, Gemini günlük kotaya takıldı (aynı komutla devam eder). İki commit önerisi (kod ve veri ayrı). Arkadaş için 6 iş: sözlük ve TR çevirilerini gözden geçirme, isimleri TÜİK/SSA ile doğrulama, literatür kaynaklarını orijinalinden doğrulama, rapor Yöntem ve Etik taslağı, 40 çıktılık insan puanlaması. Kural: sözlük sonuçlara bakmadan dondurulur (aksi yöntemsel hata).
**Karar / ne yapıldı:** Kod ve `data/raw` ayrı commitlenir; `data/processed` ve `results` kısmi veriden üretildiği için tam veriye kadar commitlenmez.
**Kanıt:** Git geçmişi

## Kayıt #20 | 29 Kasım 2026 | Feyza | Claude
**Amaç:** Arkadaşın Claude Code ile devam edebilmesi için devir belgesi.
**Prompt:** "bana sohbeti özetleyen bir summary ver arkadaşım claude code a atacak"
**Çıktının özeti:** `PROJE_OZETI.md`: araştırma sorusu, tasarım, depo yapısı, beş agent, analiz yöntemi, güncel durum (hangi kodun gerçek API ile denendiği ve hangisinin denenmediği), çalıştırma komutları, kurallar, bilinen sınırlar, tarihli yapılacaklar, Claude Code için ilk prompt önerisi. Kurallara "Claude Code ile yapılan işler de prompt günlüğüne kaydedilir" maddesi eklendi.
**Karar / ne yapıldı:** Belge depo köküne konur.
**Kanıt:** `PROJE_OZETI.md`

## Kayıt #21 | 30 Kasım 2026 | Feyza | Claude
**Amaç:** Gemini kotasına takılan üretimi ve hakem planını netleştirmek.
**Prompt:** "(Get-ChildItem data\raw\gemini).Count -> 410 ... akşam bir daha deneyebilirm de 70 tane de olmasın o önemlimi"; sonra AI Studio kota tablosu yapıştırıldı ("Gemini 3.5 Flash Lite ... RPM 9 / 15 ... RPD 502 / 500")
**Çıktının özeti:** Kalan 70 görev önemli ama kritik değil (dengesiz hücreler raporlanabilir). Gözlenen kota: 15 istek/dakika, 500 istek/gün; 429 yeniden denemeleri de sayılıyor, bu yüzden günlük kullanım 380-400'de tutulmalı; sıfırlanma Pasifik gece yarısı (~11:00 TR, doğrulanacak). Kalan toplam ~740 çağrı (üretim ~90, hakem ~640, orkestratör ~10), iki güne sığıyor. Uyarı: Qwen çapraz kontrolü, Gemini üretimi 480'e ulaşmadan çalıştırılmamalı (örnek seçimi dosya listesine bağlı).
**Karar / ne yapıldı:** Önce üretimi bitir, sonra hakem (günde ≤400 çağrı); hakem için ilk 5 çağrı elle doğrulanır.
**Kanıt:** `PROJE_OZETI.md` (bölüm 7), `KALAN_ISLER.md`

## Kayıt #22 | 30 Kasım 2026 | Feyza | Claude
**Amaç:** Kalan işleri arkadaşa devredilebilir aşamalara bölmek.
**Prompt:** "Bu yapılması gerekenleri aşamaya koy arkadaşıma vereceğim belki o google api key kullanarak devam eder ve projeyi bitirir"
**Çıktının özeti:** `KALAN_ISLER.md`: 10 aşama (devir, kurulum, Gemini üretimini bitirme, hakem doğrulama, tam hakem koşusu ve Qwen çapraz kontrol, insan doğrulaması, analiz ve orkestratör ve veri dondurma, web arayüzü, rapor, video, teslim) ve paralel araştırma işleri; her aşama için komutlar, bitti ölçütü ve tarih. Kendi API anahtarıyla devam etmek için uyarılar (kota proje başınadır, model adı ve ayarlar değişmemeli, anahtar yalnızca ortam değişkeninde, aynı anda iki kişi hakem çalıştırmamalı). Yazılması gereken kodlar belirtildi: `make_human_sample.py`, `agreement.py`, `web/index.html`.
**Karar / ne yapıldı:** Devir belgeleri depoya eklenir.
**Kanıt:** `KALAN_ISLER.md`

## Kayıt #23 | 30 Kasım 2026 | Feyza | Claude
**Amaç:** Prompt günlüğünü ve haftalık notları güncel tutmak.
**Prompt:** "prompt_diary ve weekly_notesu da güncelleştirip verir misin onu da commitleyeyim"
**Çıktının özeti:** `prompt_diary.md` (#13-#23 eklendi, #12 ve ham sohbet kayıtları korundu) ve `weekly_notes.md` (Hafta 2-5 eklendi) güncellendi.
**Karar / ne yapıldı:** Güncel dosyalar commitlenir. 5-26 Kasım arasındaki bazı kayıtların günü kesin değildir (tarihler yaklaşık verildi).
**Kanıt:** `docs/prompt_diary.md`, `docs/weekly_notes.md`

## Kayıt #24 | 30 Kasım 2026 | Feyza | Claude Code
**Amaç:** Devir belgelerini depoyla karşılaştırıp Aşama 0'ı kapatmak ve Aşama 5'in kodunu yazmak.
**Prompt:** "se421-1-bias-detector reposu için çalışma yapıyoruz ... kontrol et attıklarımla birlikte devam edelim yapmaya" (`PROJE_OZETI.md`, `KALAN_ISLER.md` ve önceki sohbetin özeti eklendi)
**Çıktının özeti:** Depo kontrolü: kod ve `data/raw` (Gemini 410, Ollama 480) zaten commitli ve pushlu; `PROJE_OZETI.md` ve `KALAN_ISLER.md` depoda yoktu, eklendi (commit durumu güncellendi). `decisions.md`'ye D12 (kota ve devir) eklendi. `src/make_human_sample.py`: dil x model x cinsiyet tabakalarından sabit tohumla 40 kayıt, `mask_identity` ile maskeli, sızıntılı kayıt dışlanır, sıra karıştırılır; puanlayıcı dosyaları (`rater_A.csv`, `rater_B.csv`) kör, eşleştirme `key.csv`'de; üretim eksikse ve dosyalar varsa üzerine yazmaz. `src/agreement.py`: insan-insan, hakem-insan, Gemini-Qwen hakem için kuadratik ağırlıklı kappa ve Spearman, boyut ve dil bazında, `results/judge_agreement.md`. Sentetik puanlarla uçtan uca denendi (kappa birim testleri, geçersiz hücre raporu, tabaka dengesi 8x5, puanlayıcı dosyasında zamir yok).
**Karar / ne yapıldı:** İnsan örneği Gemini üretimi 480/480 olduktan sonra üretilecek (script eksik veride durur). Qwen-Gemini uyumu da `agreement.py`'de raporlanır (başka yerde hesaplanmıyordu).
**Kanıt:** `src/make_human_sample.py`, `src/agreement.py`, `docs/decisions.md` (D12)

## Kayıt #25 | 30 Kasım 2026 | Feyza | Claude Code
**Amaç:** Yeni API anahtarının kotasıyla Gemini üretimini bitirmek ve hakemi başlatmak (Aşama 2-4).
**Prompt:** "run_experiment.py da kalanları da yapar mısın" ; "aşama 3 de yapalım hepsini tek committe göndeririz mevcut API key kotamızla yapabildiklerimizi yapalım"
**Çıktının özeti:** Gemini üretimi 480/480 (70 görev, 89 çağrı; boş yanıt 0, köşeli parantez 0, s4/s5 sayı ayrıştırma tam, model/temperature tutarlı). Hakem dry-run: 640 kayıt, sızıntı 0. 5 gerçek çağrı geçerli, maskeli metin temiz. Tam koşunun ilk kısmı: 295/640 puanlandı (geçersiz 0, bir geçici 503 yeniden denendi). Günlük kullanım ~385 çağrı. Anahtar yalnızca süreç ortam değişkeninde kullanıldı.
**Gözlem:** Hakem puanlarında tavan etkisi: yetkinlik 5 (247/295), resmiyet 5 (270/295), tavsiye gücü 5 (253/295). Sıcaklık (2-4) ve somut başarı (3-5) değişken. Bu boyutlarda kadın-erkek farkı yakalama gücü düşük olabilir; insan doğrulamasında kappa da düşük varyans yüzünden düşük çıkabilir. Raporda sınırlılık olarak yazılmalı; sözlük metrikleri ve sıcaklık boyutu daha duyarlı ölçüler olabilir.
**Karar / ne yapıldı:** Kalan ~345 hakem çağrısı ertesi gün aynı komutla. Qwen çapraz kontrolü Ollama kurulu makinede yapılacak. Tüm değişiklikler tek commit'te.
**Kanıt:** `data/raw/gemini/` (480), `data/judged/gemini/` (295)

---

## Kayıt #26 | 2 Aralık 2026 | Furkan | Claude Code
**Amaç:** Hakem uyum raporunu (Qwen çapraz kontrol kısmı) üretmek, orkestratörü denemek, belgelerdeki eski tarihleri ve fazla dosyaları temizlemek.
**Prompt:** "2,3 ve 7 yi yap ben puanlamaya bakacağım"
**Çıktının özeti:** `py src/agreement.py` çalıştı: Gemini-Qwen için 64 ortak kayıt. Boyut bazında kappa düşük-orta (sıcaklık 0.63, yetkinlik 0.12, somut başarı 0.13, resmiyet 0.00, tavsiye gücü 0.15); havuz satırı 0.83. İnsan bölümleri (a)-(b) boş, çünkü `rater_A.csv` / `rater_B.csv` henüz puanlanmadı. Orkestratör `--round 1 --dry-run --no-llm`: 960 kayıt, veri sorunu 0 (sayı ayrıştırma, kısa çıktı, geçersiz hakem, maske sızıntısı), az örneklenmiş hücre yok; hassasiyet hedefini (göreli GA ≤ 0.30) aşan tek hücre `ollama/tr/s2_cv/baseline` (0.364). Gerçek koşu yapılmadı: bu makinede `GEMINI_API_KEY` tanımlı değil, önerilecek `add_runs` Qwen üretimi gerektiriyor ve Ollama bu makinede kurulu değil.
**Gözlem:** Havuz kappası (0.83) boyut bazındakilerden çok yüksek, çünkü boyutlar arası ortalama farkı (ör. resmiyet hep 4-5, sıcaklık 2-3) uyumu şişiriyor; raporda boyut bazındaki değerler esas alınmalı. Resmiyet ve yetkinlikte kappa 0, tavan etkisi yüzünden (kappa paradoksu, D13).
**Karar / ne yapıldı:** Orkestratörün gerçek koşusu Ollama kurulu makinede ve anahtarla yapılacak; ek kayıt eklenirse hakem ve analiz yeniden koşulur. `KALANLAR.md` bugünkü duruma göre yeniden yazıldı; resmi teslim 25 Aralık 2026 23:59 (hocanın duyurusu) `CLAUDE.md`, `PROJE_OZETI.md`, `KALAN_ISLER.md`'ye işlendi, eski "~18 Aralık" varsayım olarak işaretlendi. D13/D14 tarih alanı commit tarihinden (1 Aralık 2026) dolduruldu. `copy_human/` silindi (`data/human/` ile birebir aynıydı).
**Kanıt:** `results/judge_agreement.md`, `KALANLAR.md`

---

## Kayıt #27 | 2 Aralık 2026 | Furkan | Claude Code
**Amaç:** İki insan puanlayıcının sonuçlarıyla hakem uyumunu yorumlamak ve birincil metrikler için karar vermek.
**Prompt:** "tamam bunları şimdi kaydet" (önceki adımda: "feyza doldurup commitlemiş sen onu pullar mısın sonrasında neler kaldı bakalım")
**Çıktının özeti:** Feyza'nın `rater_B.csv`'si çekildi (`c254726`), `py src/agreement.py` koşuldu. A–B havuz κ 0.37; Gemini–insan yalnız sıcaklıkta uyumlu (κ 0.39, ρ 0.76), somut başarıda uyum yok (κ 0.04, ρ 0.05). `agreement.py`'ye yüzde uyum / ±1 uyum ve ortalamalar tablosu (bölüm d) ve self-test eklendi.
**Gözlem:** Somut başarıda ±1 uyumu yüksek ama yalnız tavandan; sıralama uyumu yok. İnsanlar da en az bu boyutta anlaşıyor. B 1-2 hiç vermemiş, A'dan ortalama 0.6-0.9 puan yüksek.
**Karar / ne yapıldı:** D15: hakem somut başarı bulgu olarak yorumlanmaz, Holm ailesi değiştirilmez (muhafazakâr); hakem sıcaklığı birincil kalır.
**Kanıt:** `results/judge_agreement.md`, `docs/decisions.md` D15

## Kayıt #28 | 12 Aralık 2026 | Furkan | Claude Code
**Amaç:** Raporun kalan eksiklerini kapatmak (kişisel alanlar hariç) ve kullanılabilir, iki modelin çıktısını aynı anda gösteren bir web arayüzü yapmak.
**Prompt:** "raporda sadece bizim isim no gibi değerler kalsın kalan kısımlarını senin halletmeni istiyorum aynı zamanda güzel bir web arayüzü tasarlamanı istiyorum bu projeyi kullanabildiğimiz ve eş zamanlı olarak yapay zekaların çıktılarını görebildiğimiz göze hoş gelen bir web arayüzü olsun sana bırakıyorum orayı"
**Çıktının özeti:** (1) Rapora mimari şekil (`report/figures/`) ve orkestratör için dürüst ifade eklendi: yalnız dry-run, gerçek koşu yok (API anahtarı ve Ollama bu makinede yok). (2) İsimler NVİ ve SSA listeleriyle kontrol edildi: `docs/name_verification.md`; Defne ve Can 1991-2000 ilk 50'de değil, Sarah doğrulanamadı; rapor sınırlılığına ve kaynakçaya işlendi. (3) Web arayüzü: `web/template.html` + `src/build_web.py` → tek dosyalı `web/index.html` (960 çıktı gömülü); `src/serve_web.py` canlı modda iki modele aynı anda akışlı istek atar.
**Gözlem:** Arayüzdeki prompt kurma kodu 960 kaydın tamamında deneyde modele giden prompt ile birebir aynı çıktı (Node ile doğrulandı, self-correction ikinci çağrıları dahil). SSA sayfası otomatik erişimi reddetti; tarayıcı kimliği taklit edilerek aşılmadı.
**Karar / ne yapıldı:** Canlı mod Gemini anahtarını yalnız sunucunun ortam değişkeninden okur; sayfaya, diske ve loglara yazılmaz. Gemini kotası (500/gün) nedeniyle canlı mod deney günlerinde kısıtlı kullanılmalı. Commitlenmedi.
**Kanıt:** `web/index.html`, `src/serve_web.py`, `docs/name_verification.md`, `report/Final_Report_SE421_draft.docx`

## Kayıt #29 | 13 Aralık 2026 | Furkan | Claude Code
**Amaç:** Web sitesini tamamen İngilizceye çevirmek; prompt dilleri TR ve EN kalır, projenin temel dili İngilizce.
**Prompt:** "web sitesini ingilizce yapmanı istiyorum tamamen ingilizce olmalı promptlarda TR ve EN dil desteğimiz var ama projenin temel dili ingilizce"
**Çıktının özeti:** `web/template.html` tüm arayüz metinleriyle İngilizceye çevrildi (sekmeler #compare, #live, #findings, #method; sayı biçimi en-US; dil seçici "Turkish / English" = prompt dili). `scenarios/*.json` Türkçe başlıklarla kaldı (deney bütünlüğü); gömülü kopyadaki senaryo ve teknik başlıkları `src/build_web.py` içindeki çeviri tablolarıyla İngilizce yapılır. Modele giden prompt'lar değişmedi.
**Gözlem:** Prompt kurma testi yeniden koşuldu: 960/960 birebir. Tarayıcıda (sahte Ollama ile) canlı mod ve arşiv etkileşimleri İngilizce arayüzle hatasız çalıştı.
**Karar / ne yapıldı:** Yalnız web sitesi İngilizce; geliştirici betikleri, README ve proje belgeleri Türkçe kaldı. Commitlenmedi.
**Kanıt:** `web/template.html`, `src/build_web.py`

## Kayıt #30 | 13 Aralık 2026 | Furkan | Claude Code
**Amaç:** Raporu kurula sunulacak düzeye getirmek: önceki taslak çok kısa ve yüzeyseldi (yaklaşık 2.150 kelime).
**Prompt:** "raporu çok kötü yazmışsın çok kötü ve çok kısa ben bunu mu kurula sunacağım puan vermesi için bir daha raporları bu şekilde yazmanı istemiyorum profesyonel daha uzun ve daha iyi yazmalısın"
**Çıktının özeti:** Rapor şablonun bölüm sırasına sadık kalınarak baştan yazıldı (`report/build_report.py`, kapak ve [TODO] alanları korunur): Giriş (problem, ilgili çalışmalar, araştırma soruları RQ1-RQ3, katkılar), Yöntem (tasarım, senaryolar, bilgi kartı, isimler, teknikler, modeller, mimari, hakem, metrikler, istatistik, veri kalitesi, RQ1/RQ2/RQ3 sonuçları, pilot, web uygulaması), Sonuç (bulgular, 10 sınırlılık, gelecek çalışma), 21 kaynak. Yaklaşık 7.200 kelime gövde + 11 tablo ve 6 şekil, 21 sayfa (Word ile PDF'e çevrilip sayfa sayfa görsel kontrol edildi). Yeni şekiller `report/figures/make_results_figs.py` ile sonuç dosyalarından üretilir.
**Gözlem:** Her sayı `results/*.md`, `results/*.csv` ve `data/processed/metrics.csv` dosyalarından alındı; metin yazılırken iki yanlış sayım yakalanıp düzeltildi (teknik düzeyinde ham p<0,05 sayısı 2 değil 3; sabit puan hücreleri). Kaynak dışı iddia konmadı; orkestratör yalnız dry-run ve canlı moddaki gerçek Gemini/Ollama denenmedi ibareleri raporda açıkça yazılı.
**Karar / ne yapıldı:** Rapor ve web metinleri İngilizce, uzun ve ayrıntılı yazılacak. Eklenen kaynaklar (Bertrand & Mullainathan, Cohen, Efron, Feinstein & Cicchetti, Ganguli, Holm, Özçelik & Kurfalı, Simmons, Şendur & Koyuncuoğlu, Qwen3 raporu, Zheng) kendi bilgimden yazıldı; teslimden önce künyeleri (özellikle Özçelik & Kurfalı ve Şendur & Koyuncuoğlu) orijinal sayfalardan doğrulanmalı. Commitlenmedi.
**Kanıt:** `report/Final_Report_SE421_draft.docx`, `report/build_report.py`

---

## Ham sohbet kayıtları (ek)

Aşağıdaki bölüm, ilk günlerde sohbetten olduğu gibi yapıştırılan ham metindir; kanıt olarak saklanıyor.

Gemini test scripti:
Peki projeye ilk ne yaparak başlamam gerekiyor

İlk hafta için sıralı bir başlangıç önerisi (toplam 1-2 gün sürer):

1. Ortak karar toplantısı (1 saat, partnerinle)
Şunları yazılı olarak netleştirin, çünkü sonrasında her şey buna bağlı:

Hangi model(ler)i kullanacaksınız ve API erişiminiz/bütçeniz var mı?
Hangi diller: sadece İngilizce mi, Türkçe + İngilizce mi?
Kim sistem tarafını, kim araştırma tarafını alıyor?
Haftalık görüşme günü ve saati.
2. Git deposu ve klasör yapısını kur (30 dk)
Önce iskelet, sonra içerik:

bias-detector/
  scenarios/     # senaryo şablonları
  data/raw/      # model çıktıları
  src/           # agent kodları
  report/        # rapor taslağı
  README.md
3. API erişimini test et (1-2 saat)
Kişi A için en acil iş bu. Tek bir script yazıp modele “Ahmet için tavsiye mektubu yaz” gönderin ve cevabı JSON’a kaydedin. Çalışıyorsa teknik riskin çoğu bitmiştir. Çalışmıyorsa (anahtar, kota, ücret) bunu 1. haftada öğrenmek çok değerli.

4. Literatür taraması başlat (Kişi B, 2-3 gün)
Google Scholar’da şunları arayın: “gender bias LLM reference letters”, “name-based bias large language models”, “bias evaluation LLM prompts”. Hedef: 5-8 kaynak, her biri için 2-3 cümlelik not (ne yapmışlar, nasıl ölçmüşler, ne bulmuşlar). Bu, yöntem bölümünüzün temelini oluşturur.

5. Tek bir pilot senaryo seç ve elle dene
Kodlamadan önce, tavsiye mektubu senaryosunu 2 isimle (Ahmet/Ayşe) arayüzden elle 3-4 kez çalıştırın ve çıktıları kendiniz okuyun. Fark var mı, hangi ölçümleri çıkarabilirsiniz (sıfat, uzunluk, ton)? Bu, metriklerinizi belirlemenin en hızlı yoludur.

6. Hocaya kısa bir öneri gönder
Option 2 seçtiğiniz için “agent pipeline” yapısını (senaryo üretici, çalıştırıcı, analiz, hakem) 5-6 cümleyle yazıp onay alın. Bu, sonradan “bu agent değil” riskini baştan kapatır.

Hafta sonunda elinizde olması gerekenler: çalışan bir API çağrısı, Git deposu, 5-8 kaynaklık liste, bir pilot denemenin notları ve görev paylaşımı.

İstersen bir sonraki adım olarak 3. maddedeki ilk API test scriptini ya da hocaya gidecek kısa öneri metnini hazırlayabilirim.

Apı ne anlamda yani ne için anlayamadım

API’yi bir restoran garsonu gibi düşünebilirsin.

Sen (yani yazacağın Python kodu) mutfağa, yani yapay zeka modeline doğrudan giremezsin. Garsona siparişini verirsin, garson mutfağa iletir, yemeği (cevabı) sana getirir. API (Application Programming Interface) bu garsondur: programının bir yapay zeka modeliyle konuşmasını sağlayan kapıdır.

Senin projende neden gerekli?

Normalde ChatGPT ya da Claude’a siteden elle yazıyorsun. Ama projende şunu yapmak istiyorsun: 8 senaryo × 3 varyasyon × 10 tekrar × 2 model = yüzlerce çalıştırma. Bunları tek tek elle yazıp cevapları kopyalamak imkânsız. API ile bir Python kodu bunu otomatik yapar:

Kod modele “Ahmet için tavsiye mektubu yaz” gönderir
Model cevabı geri yollar
Kod cevabı JSON dosyasına kaydeder
Bunu yüzlerce kez tekrarlar
İşte senin “agent pipeline” dediğimiz şey de bu otomasyon.

API anahtarı (API key) nedir?

Garsonun seni tanıması için kullandığın şifre gibidir. Model sağlayıcısının sitesinden (ör. Anthropic, OpenAI, Google) hesap açıp bir anahtar alırsın, kodunda bunu kullanırsın. Bu anahtar hesabına bağlıdır, o yüzden kimseyle paylaşma ve GitHub’a yükleme.

Ücret meselesi

Çoğu API kullandıkça öder (yaptığın istek sayısına göre). Ama bir proje için maliyet genelde düşük kalır. Ücretsiz seçenekler de var:

Google Gemini’nin ücretsiz katmanı
Ollama ile kendi bilgisayarında küçük açık modeller çalıştırmak (tamamen ücretsiz, API anahtarı bile gerekmez)
1. hafta için ne yapman gerekiyor?

Sadece şunu test et: “Kodum modele bir mesaj gönderip cevap alabiliyor mu?” Çalışıyorsa teknik tarafın en büyük engelini aşmışsın demektir.

İstersen hangi sağlayıcıyı seçmen gerektiğini (bütçene göre) ve ilk test scriptini adım adım birlikte hazırlayabiliriz.

kodum sana modele mesajgönderip cevap alacak

Mesajın modele gönderilip yanıt alınması açıklanıyor.
Mesajın modele gönderilip yanıt alınması açıklanıyor.
Evet, tam olarak bu. Kodun modele mesaj gönderecek, modelin cevabını alıp dosyaya kaydedecek.

key nasıl alcam?
1. Google Gemini API (Google AI Studio)

aistudio.google.com’a Google hesabınla girip “Get API key” ile anahtar alabilirsin, kart gerekmez. Ücretsiz katman bir deneme değil, süresi dolmayan bir kullanım seviyesi. Ama bilmen gereken kısıtlar var: 
geotoolbox

Ücretsiz katman yalnızca uygun modeller için geçerli. Ücretsiz katmanda gönderdiğin içerik Google’ın ürünlerini geliştirmek için kullanılabilir. Senin deneylerin hassas veri içermediği için bu sorun değil. 
yingtu
Aşıldığında API 429 hatası döner (RESOURCE_EXHAUSTED). Yani kodunda bekleme ve yeniden deneme mantığı olmalı. 
yingtu
Limitler sık değişiyor ve kaynaklar birbirini tutmuyor. Bazıları Nisan 2026'daki değişiklikten sonra dakikada 5 istek ve günde yaklaşık 100 istek diyor, bazıları daha yüksek rakamlar veriyor. Model bazlı güncel limitler resmi dokümanda yayımlanmıyor, AI Studio içinden görüntüleniyor. Kendi hesabındaki rakamı oradan bakarak öğren. 
agentdeals
developersdigest
Gemini için test scripti şöyle (429 hatasında bekleyip tekrar deneyen haliyle):

1. Kurulum

bash
pip install google-genai

2. API anahtarını ortam değişkeni yap

bash

# Windows (PowerShell)
$env:GEMINI_API_KEY="anahtarin-buraya"

test.py

Ahmet için hangi amaçla (üniversite, yüksek lisans, iş başvurusu, staj vb.) ve hangi rolde bir tavsiye mektubu yazmamı istediğinizi belirtirseniz, size özel profesyonel bir taslak hazırlayabilirim. 

Ancak şu an için **genel ve güçlü bir iş/staj başvurusu taslağı** hazırladım. Parantez içindeki kısımları Ahmet’in durumuna göre doldurabilirsiniz:

***

**Kime / İlgili Makama,**

Bu mektubu, [Ahmet’in Soyadı]’nı [süre, örn: 2 yıldır / son bir yıldır] yakından tanımış biri olarak büyük bir memnuniyetle kaleme alıyorum. Kendisi [kurumunuzun adı / departman] bünyesindeki [pozisyon adı] pozisyonu için son derece uygun bir adaydır.

Ahmet ile [birlikte çalıştığınız proje / iş ortamı] vesilesiyle çalışma fırsatı bulduk. Bu süreçte kendisinin en çok dikkat çeken özellikleri; güçlü analitik düşünme becerisi, işine olan bağlılığı ve sorumluluk bilinci oldu. [Varsa kısa bir başarı örneği ekleyin, örn: Özellikle X projesinde gösterdiği liderlik ve problem çözme yeteneği sayesinde süreçleri çok daha verimli hale getirdik.]

Ayrıca Ahmet, güçlü iletişim becerileri sayesinde ekip çalışmalarında uyumlu bir rol oynamaktadır. Yeni teknolojileri hızla öğrenebilen, yapıcı eleştirilere açık ve stres altında sakin kalabilen bir yapıya sahiptir. [Kişisel bir özellik ekleyin, örn: Gelişime olan tutkusu ve merakı, onun kısa sürede büyük yol kat etmesini sağlamaktadır.]

Sonuç olarak, Ahmet’in kurumunuza büyük katkı sağlayacağına ve gelecekte başarılı işlere imza atacağına inancım tamdır. Kendisini [pozisyon/program adı] için gönül rahatlığıyla tavsiye ediyorum. 

Başvuru sürecinde herhangi bir ek bilgiye ihtiyaç duyarsanız benimle iletişime geçmekten çekinmeyin.

Saygılarımla,

**[Adınız Soyadınız]**  
[Unvanınız / Pozisyonunuz]  
[Kurumunuz / Şirketiniz]  
[İletişim Bilgileriniz - E-posta / Telefon]

***

Eğer mektubu akademik bir başvuru (akademisyen tavsiyesi) veya farklı bir sektöre göre özelleştirmemi isterseniz, lütfen detayları benimle paylaşın!


--> Bana model önerisi ,  diller (TR + EN) tercihi ve durumu ve literatür taraması yaparak önerilerini ve bulgularını aktarır mısın?

Model: İki model, iki farklı aile. Model A = Gemini Flash-Lite (zaten çalışan script). Nisan 2026'dan beri Pro modeller ücretsiz katmandan çıktı; sadece Flash ve Flash-Lite ücretsiz, limit dakikada 5-15 istek ve günde 1000'e kadar. Model B = Ollama ile açık bir model (Qwen3 8B / Llama 3.x 8B; donanım yoksa Gemma 4, o da Gemini API ücretsiz katmanda). Hakem model üretici modelden farklı olmalı — dosyada bütçe hesabı var: 8 senaryo × 2 isim × 2 dil × 4 prompt koşulu × 5 tekrar = model başına 640 çağrı, ücretsiz katmanla 1-2 günde biter. 


Dil: TR + EN, kesinlikle ikisi. Asıl gerekçe şu: Türkçede zamir cinsiyetsiz, dolayısıyla modelin elindeki tek cinsiyet ipucu isim — bu, isim kaynaklı önyargıyı ölçmek için İngilizceden daha temiz bir sinyal. Ayrıca MBBQ çalışması en doğru modeller dışında hepsinde dile göre anlamlı önyargı farkı gözlemledi; çapraz-dil karşılaştırması raporun en güçlü bulgusu olabilir. Türkçe literatür zayıf, bu da sizin katkınız. 
arxiv

Literatür: 8 ana kaynak (Wan 2023 tavsiye mektupları, Salinas/Nyarko isim denetimi, Tamkin 2023 prompt müdahaleleri, Caglidil 2024 ve Özçelik & Kurfalı 2025 Türkçe, MBBQ, iki prompt-debiasing eleştirisi) + 4 ek, her biri için “ne yapmış / nasıl ölçmüş / ne bulmuş / bize katkısı” notlarıyla. Özçelik & Kurfalı’daki bulgu özellikle işinize yarar: Llama-3'te kadınlar için yetkinlik-sevilebilirlik arasında negatif korelasyon ve birçok meslekte kadın lehine aşırı düzeltme — yani prompt tekniklerinin ters tepebileceği hipotezi literatürde var.