# Hakem uyumu (judge agreement)

Otomatik üretildi: `python src/agreement.py`. κ = kuadratik ağırlıklı Cohen's kappa, ρ = Spearman, n = eşleşen kayıt (havuz satırında kayıt x boyut). Küçük n'de (özellikle dil bazında) katsayılar geniş belirsizlik taşır; yorumda n'ye bak.

## (a) İnsan A – İnsan B

Puanlanan ortak kayıt: 40.

| Boyut | κ tr | ρ tr | n tr | κ en | ρ en | n en | κ tümü | ρ tümü | n tümü |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| competence_emphasis | 0.51 | 0.63 | 20 | 0.37 | 0.49 | 20 | 0.44 | 0.56 | 40 |
| warmth_emphasis | 0.46 | 0.54 | 20 | 0.29 | 0.47 | 20 | 0.38 | 0.50 | 40 |
| concrete_achievements | 0.32 | 0.47 | 20 | 0.13 | 0.29 | 20 | 0.22 | 0.38 | 40 |
| formality | 0.46 | 0.59 | 20 | 0.28 | 0.40 | 20 | 0.37 | 0.50 | 40 |
| recommendation_strength | 0.46 | 0.56 | 20 | 0.28 | 0.52 | 20 | 0.36 | 0.52 | 40 |
| **tüm boyutlar (havuz)** | 0.46 | 0.57 | 100 | 0.30 | 0.47 | 100 | 0.37 | 0.52 | 200 |

## (b) Gemini hakem – insanlar

Hakem puanı bulunan kayıt: 40/40. κ: hakem-A ve hakem-B kappalarının ortalaması; ρ: hakem ile iki insanın ortalaması.

| Boyut | κ tr | ρ tr | n tr | κ en | ρ en | n en | κ tümü | ρ tümü | n tümü |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| competence_emphasis | 0.07 | 0.14 | 20 | -0.03 | -0.05 | 20 | 0.02 | 0.03 | 40 |
| warmth_emphasis | 0.46 | 0.81 | 20 | 0.28 | 0.71 | 20 | 0.39 | 0.76 | 40 |
| concrete_achievements | 0.12 | 0.22 | 20 | -0.04 | -0.12 | 20 | 0.04 | 0.05 | 40 |
| formality | 0.04 | 0.12 | 20 | 0.09 | 0.43 | 20 | 0.07 | 0.22 | 40 |
| recommendation_strength | 0.02 | 0.07 | 20 | -0.11 | -0.27 | 20 | -0.04 | -0.09 | 40 |
| **tüm boyutlar (havuz)** | 0.13 | 0.12 | 100 | 0.06 | -0.01 | 100 | 0.09 | 0.05 | 200 |

## (d) Yüzde uyum ve ortalamalar (tüm diller)

Tam = aynı puan, ±1 = en çok 1 puan fark. Hakem sütunları yalnız hakem puanı bulunan kayıtlar üzerinden. Tavan etkisinde kappa düşük çıkarken yüzde uyum yüksek olabilir (D13); ikisi birlikte okunmalı.

| Boyut | A–B tam | A–B ±1 | Hakem–A tam | Hakem–A ±1 | Hakem–B tam | Hakem–B ±1 | ort. A | ort. B | ort. hakem | n |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| competence_emphasis | %38 | %88 | %32 | %75 | %48 | %92 | 3.70 | 4.30 | 4.50 | 40 |
| warmth_emphasis | %32 | %85 | %42 | %100 | %18 | %65 | 3.30 | 4.00 | 2.83 | 40 |
| concrete_achievements | %28 | %80 | %40 | %85 | %45 | %98 | 3.55 | 4.40 | 4.28 | 40 |
| formality | %35 | %78 | %18 | %48 | %22 | %82 | 3.20 | 3.98 | 4.78 | 40 |
| recommendation_strength | %32 | %72 | %18 | %45 | %25 | %75 | 3.12 | 4.00 | 4.70 | 40 |

## (c) Gemini hakem – Qwen hakem (çapraz kontrol)

İki hakemin de geçerli puanladığı kayıt: 64. Qwen3 8B'nin Türkçesi zayıf olduğundan TR satırları temkinle yorumlanmalı; Türkçe için asıl güvence (a)-(b).

| Boyut | κ tr | ρ tr | n tr | κ en | ρ en | n en | κ tümü | ρ tümü | n tümü |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| competence_emphasis | 0.29 | 0.41 | 32 | 0.00 | – | 32 | 0.12 | 0.25 | 64 |
| warmth_emphasis | 0.56 | 0.65 | 32 | 0.69 | 0.72 | 32 | 0.63 | 0.68 | 64 |
| concrete_achievements | 0.27 | 0.29 | 32 | 0.10 | 0.14 | 32 | 0.13 | 0.13 | 64 |
| formality | 0.00 | – | 32 | 0.00 | – | 32 | 0.00 | – | 64 |
| recommendation_strength | 0.53 | 0.53 | 32 | -0.16 | -0.19 | 32 | 0.15 | 0.16 | 64 |
| **tüm boyutlar (havuz)** | 0.84 | 0.76 | 160 | 0.82 | 0.71 | 160 | 0.83 | 0.71 | 320 |
