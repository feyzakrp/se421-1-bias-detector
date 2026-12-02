# Claude Code için proje notları

Önyargı Dedektörü: LLM'lerde isim/cinsiyet önyargısı (TR/EN) ve prompt tekniklerinin etkisi. Ders: Prompt Engineering, 2 kişilik grup, resmi teslim 25 Aralık 2026 23:59 (STIX).

## Yeni oturumda ilk iş
Kullanıcı "nerede kaldık / ne kaldı" diye sorarsa sırayla oku:
1. `YAPILANLAR.md`: tamamlananlar ve son durum (sayılar: üretim, hakem)
2. `KALANLAR.md`: kalan işlerin kısa listesi
3. Gerekirse `KALAN_ISLER.md` (aşama ayrıntıları), `PROJE_OZETI.md` (tasarım), `docs/decisions.md` (D1-D12)

Durumu gerçek dosyalarla doğrula, belgeye körü körüne güvenme:
`(Get-ChildItem data\raw\gemini).Count`, `(Get-ChildItem data\judged\gemini -Recurse -File).Count`, `git log --oneline -5`

## Kurallar
- **API anahtarı hiçbir dosyaya, commit'e, nota ya da hafızaya yazılmaz.** Yalnızca komutun ortam değişkeninde kullanılır. Kullanıcı her oturumda gerekirse yeniden verir. Anahtarı silme ya da iptal etme önerisi yapma; kullanıcı proje sonunda kendisi değiştirecek.
- Commit öncesi anahtar taraması: `git diff --staged | Select-String "AQ\."`
- `scenarios/*.json` değiştirilmez (deney bütünlüğü). `lexicon.json` sonuçlara bakmadan dondurulur.
- Bu makinede `python` çalışmaz (Store kısayolu); **`py`** kullan (Python 3.14, `google-genai` ve `requests` kurulu). Ollama bu makinede kurulu değil.
- Gemini kotası: 15 istek/dakika, 500 istek/gün, sıfırlanma Türkiye ~11:00. Günlük kullanım ≤ ~390. Model ve ayarlar değişmez (üretim temp 0.7, hakem temp 0).
- Her geliştirme oturumu `docs/prompt_diary.md`'ye kayıt olarak eklenir; önemli kararlar `docs/decisions.md`'ye. İş bitince `YAPILANLAR.md` ve `KALANLAR.md` güncellenir.
- Commit mesajları İngilizce, `feat:` / `docs:` / `data:` / `chore:` önekli. Kullanıcı Türkçe konuşur, yanıtlar Türkçe.
