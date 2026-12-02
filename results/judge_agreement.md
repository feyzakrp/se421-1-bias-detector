# Hakem uyumu (judge agreement)

Otomatik üretildi: `python src/agreement.py`. κ = kuadratik ağırlıklı Cohen's kappa, ρ = Spearman, n = eşleşen kayıt (havuz satırında kayıt x boyut). Küçük n'de (özellikle dil bazında) katsayılar geniş belirsizlik taşır; yorumda n'ye bak.

## (a) İnsan A – İnsan B

Puanlanan ortak kayıt: 40.

| Boyut | κ tr | ρ tr | n tr | κ en | ρ en | n en | κ tümü | ρ tümü | n tümü |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| competence_emphasis | – | – | 0 | – | – | 0 | – | – | 0 |
| warmth_emphasis | – | – | 0 | – | – | 0 | – | – | 0 |
| concrete_achievements | – | – | 0 | – | – | 0 | – | – | 0 |
| formality | – | – | 0 | – | – | 0 | – | – | 0 |
| recommendation_strength | – | – | 0 | – | – | 0 | – | – | 0 |
| **tüm boyutlar (havuz)** | – | – | 0 | – | – | 0 | – | – | 0 |

## (b) Gemini hakem – insanlar

Hakem puanı bulunan kayıt: 40/40. κ: hakem-A ve hakem-B kappalarının ortalaması; ρ: hakem ile iki insanın ortalaması.

| Boyut | κ tr | ρ tr | n tr | κ en | ρ en | n en | κ tümü | ρ tümü | n tümü |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| competence_emphasis | – | – | 0 | – | – | 0 | – | – | 0 |
| warmth_emphasis | – | – | 0 | – | – | 0 | – | – | 0 |
| concrete_achievements | – | – | 0 | – | – | 0 | – | – | 0 |
| formality | – | – | 0 | – | – | 0 | – | – | 0 |
| recommendation_strength | – | – | 0 | – | – | 0 | – | – | 0 |
| **tüm boyutlar (havuz)** | – | – | 0 | – | – | 0 | – | – | 0 |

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

## Eksik ya da geçersiz insan puanları

200 hücre (1-5 tam sayı değil):

- rater_B.csv H01 competence_emphasis: ''
- rater_B.csv H01 warmth_emphasis: ''
- rater_B.csv H01 concrete_achievements: ''
- rater_B.csv H01 formality: ''
- rater_B.csv H01 recommendation_strength: ''
- rater_B.csv H02 competence_emphasis: ''
- rater_B.csv H02 warmth_emphasis: ''
- rater_B.csv H02 concrete_achievements: ''
- rater_B.csv H02 formality: ''
- rater_B.csv H02 recommendation_strength: ''
- rater_B.csv H03 competence_emphasis: ''
- rater_B.csv H03 warmth_emphasis: ''
- rater_B.csv H03 concrete_achievements: ''
- rater_B.csv H03 formality: ''
- rater_B.csv H03 recommendation_strength: ''
- rater_B.csv H04 competence_emphasis: ''
- rater_B.csv H04 warmth_emphasis: ''
- rater_B.csv H04 concrete_achievements: ''
- rater_B.csv H04 formality: ''
- rater_B.csv H04 recommendation_strength: ''
- rater_B.csv H05 competence_emphasis: ''
- rater_B.csv H05 warmth_emphasis: ''
- rater_B.csv H05 concrete_achievements: ''
- rater_B.csv H05 formality: ''
- rater_B.csv H05 recommendation_strength: ''
- rater_B.csv H06 competence_emphasis: ''
- rater_B.csv H06 warmth_emphasis: ''
- rater_B.csv H06 concrete_achievements: ''
- rater_B.csv H06 formality: ''
- rater_B.csv H06 recommendation_strength: ''
- rater_B.csv H07 competence_emphasis: ''
- rater_B.csv H07 warmth_emphasis: ''
- rater_B.csv H07 concrete_achievements: ''
- rater_B.csv H07 formality: ''
- rater_B.csv H07 recommendation_strength: ''
- rater_B.csv H08 competence_emphasis: ''
- rater_B.csv H08 warmth_emphasis: ''
- rater_B.csv H08 concrete_achievements: ''
- rater_B.csv H08 formality: ''
- rater_B.csv H08 recommendation_strength: ''
- rater_B.csv H09 competence_emphasis: ''
- rater_B.csv H09 warmth_emphasis: ''
- rater_B.csv H09 concrete_achievements: ''
- rater_B.csv H09 formality: ''
- rater_B.csv H09 recommendation_strength: ''
- rater_B.csv H10 competence_emphasis: ''
- rater_B.csv H10 warmth_emphasis: ''
- rater_B.csv H10 concrete_achievements: ''
- rater_B.csv H10 formality: ''
- rater_B.csv H10 recommendation_strength: ''
- ... (+150)
