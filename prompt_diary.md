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