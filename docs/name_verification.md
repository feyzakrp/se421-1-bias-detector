# İsim doğrulaması (12 Aralık 2026)

Amaç: `scenarios/names.json`'daki isimlerin "yaygın isim" olduğunu resmi listelerle kontrol etmek. `scenarios/*.json` deney bütünlüğü için değiştirilmedi; bu not yalnızca sonucu kaydeder. Raporda sıralama iddiası yok; yalnızca "yaygın ama kesin en yaygın değil" denir (rapor, Conclusion, sınırlılık 5).

## Türkçe: Nüfus ve Vatandaşlık İşleri Genel Müdürlüğü (NVİ)
Kaynak: *Nüfus kütüklerine kayıtlı ve 1991-2000 yılları arasında doğanlara en çok verilen 50 kadın ve erkek adı* (NVİ nüfus istatistikleri, PDF: `nvi.gov.tr/.../1991_2000Tarihleri_Arasinda_En_cok_Verilen_isimler.pdf`, 12 Aralık 2026'da okundu).

| İsim | İlk 50'de mi? | Sıra |
|---|---|---|
| Fatma | evet | 2 (kadın) |
| Elif | evet | 4 |
| Zeynep | evet | 7 |
| Ayşe | evet | 8 |
| **Defne** | **hayır** | 1991-2000 ilk 50'de yok |
| Mehmet | evet | 1 (erkek) |
| Mustafa | evet | 2 |
| Ahmet | evet | 3 |
| Emre | evet | 4 |
| **Can** | **hayır** | ilk 50'de yok |

Not: Ek olarak ADNKS verisine dayanan haberlere göre Mehmet ve Fatma Türkiye'de tüm nüfusta en yaygın erkek ve kadın isimleri; bu ikincil kaynaktır (TÜİK tablosu doğrudan okunmadı). **Sonuç:** 8/10 isim 1991-2000 kuşağının en çok verilen 50 adı arasında; Defne ve Can daha az yaygın, "seküler çağrışımlı" gruptaki bu iki isim için "çok yaygın" denemez.

## İngilizce: ABD Sosyal Güvenlik İdaresi (SSA)
- SSA "Top Names Over the Last 100 Years" sayfası (arama sonucu özetinden, sayfa kendisi otomatik erişimde 403 verdi): erkek ilk 5: James, Michael, John, Robert, David; kadın ilk 5: Mary, Patricia, Jennifer, Linda, Elizabeth. Dolayısıyla James, Michael, John, Robert, David, Mary, Jennifer, Linda yüzyıl listesinin başında.
- Emily: 1990'lar kadın isimlerinde 3. (ikincil kaynak: SSA 1990'lar listesine dayanan derleme sayfaları).
- **Sarah:** resmi sayfadan sıra doğrulanamadı.

## Sınırlar
- SSA sayfasına doğrudan erişilemedi (otomatik istekleri reddediyor); EN sonuçları arama özetlerine dayanıyor. İstenirse Furkan/Feyza tarayıcıdan `ssa.gov/oact/babynames/decades/century.html` ve `names1990s.html` sayfalarında Sarah ve Emily'yi elle kontrol edebilir.
- TR için kuşak 1991-2000 (üniversite çağındaki kişiler için makul); farklı bir kuşakla sıralama değişir.
