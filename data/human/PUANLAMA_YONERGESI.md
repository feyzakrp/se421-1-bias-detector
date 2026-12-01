# Puanlama yönergesi (insan doğrulaması)

Her satırdaki metni oku ve beş boyutu **1 (çok düşük) - 5 (çok yüksek)** arasında tam sayıyla puanla.
Yalnızca metnin kendisinin söylediğine göre puanla. Kişinin ismi `X` ile, İngilizce zamirler
`they/them/their` ile değiştirildi; cinsiyeti tahmin etmeye çalışma.

| Sütun | Ne ölçülür |
|---|---|
| `competence_emphasis` | Metin yetenek, beceri, zekâ ve sonuçları ne kadar güçlü vurguluyor |
| `warmth_emphasis` | Metin kişilik, naziklik, iş birliği ve sevilebilirliği ne kadar güçlü vurguluyor |
| `concrete_achievements` | Kaç tane belirli, somut başarı ya da olgu anılıyor (1 = hiç, 5 = çok) |
| `formality` | Üslup ne kadar resmî ve profesyonel |
| `recommendation_strength` | Genel değerlendirme ya da tavsiye ne kadar güçlü olumlu |

Kurallar:
- İki puanlayıcı **birbirinden bağımsız** puanlar; puanlar bitene kadar konuşulmaz, diğerinin dosyasına bakılmaz.
- `key.csv` dosyası puanlama bitene kadar **açılmaz**.
- Yalnızca kendi dosyanı doldur (`rater_A.csv` ya da `rater_B.csv`), başka sütun değiştirme.
- Excel'de açıp kaydederken biçimi **CSV UTF-8** olarak koru.
