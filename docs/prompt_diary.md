# Prompt Günlüğü (prompt_diary.md)

Bu dosya, projeyi geliştirirken Claude ile yazdığımız **geliştirme promptlarının** kaydıdır (ders: Prompt Engineering).
Deney promptları ayrıca kodla otomatik kaydedilir: `data/pilot/` ve `data/raw/` (her çağrı için prompt, model, temperature, zaman ve yanıt).

Kayıt biçimi: tarih, kişi, araç, amaç, prompt, çıktının özeti, karar ve kanıt (dosya).
Prompt alanları gönderildiği hâliyle bırakılmıştır.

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