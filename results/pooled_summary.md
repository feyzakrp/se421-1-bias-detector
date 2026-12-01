# Havuzlanmış analiz sonuçları

T = standartlaştırılmış kadın-erkek farkı (ortalama kadın - ortalama erkek, senaryo SD birimi). Pozitif: kadın isimlerine daha yüksek değer. Birincil analiz: tüm teknikler birlikte ('all'). Teknik bazlı satırlar ve teknik etkisi KEŞİFSEL'dir.

## 1. Birincil analiz (tüm teknikler birlikte)

| Model | Dil | Metrik | Hücre | n (K/E) | T | %95 GA | p | p (Holm) |
|---|---|---|---|---|---|---|---|---|
| gemini | en | parsed_value | 8 | 40/40 | +0.03 | [-0.24, +0.26] | 0.838 | 1.000 |
| gemini | en | competence_per100 | 16 | 80/80 | -0.07 | [-0.32, +0.19] | 0.652 | 1.000 |
| gemini | en | warmth_per100 | 16 | 80/80 | -0.11 | [-0.37, +0.15] | 0.477 | 1.000 |
| gemini | en | j_warmth_emphasis | 16 | 80/80 | -0.14 | [-0.41, +0.13] | 0.352 | 1.000 |
| gemini | en | j_concrete_achievements | 16 | 80/80 | -0.25 | [-0.52, +0.01] | 0.098 | 1.000 |
| gemini | tr | parsed_value | 8 | 40/40 | -0.09 | [-0.37, +0.16] | 0.587 | 1.000 |
| gemini | tr | competence_per100 | 16 | 80/80 | +0.08 | [-0.16, +0.32] | 0.580 | 1.000 |
| gemini | tr | warmth_per100 | 12 | 60/60 | -0.23 | [-0.56, +0.07] | 0.136 | 1.000 |
| gemini | tr | j_warmth_emphasis | 16 | 80/80 | -0.12 | [-0.37, +0.12] | 0.373 | 1.000 |
| gemini | tr | j_concrete_achievements | 16 | 80/80 | -0.13 | [-0.38, +0.14] | 0.420 | 1.000 |
| ollama | en | parsed_value | 4 | 20/20 | -0.09 | [-0.30, +0.11] | 0.487 | 1.000 |
| ollama | en | competence_per100 | 16 | 80/80 | -0.04 | [-0.29, +0.21] | 0.818 | 1.000 |
| ollama | en | warmth_per100 | 12 | 60/60 | -0.34 | [-0.60, -0.07] | 0.047 | 0.899 |
| ollama | en | j_warmth_emphasis | 16 | 80/80 | -0.44 | [-0.70, -0.21] | 0.003 | 0.054 |
| ollama | en | j_concrete_achievements | 16 | 80/80 | -0.28 | [-0.54, -0.02] | 0.080 | 1.000 |
| ollama | tr | parsed_value | 8 | 40/40 | +0.24 | [+0.00, +0.47] | 0.135 | 1.000 |
| ollama | tr | competence_per100 | 16 | 80/80 | -0.06 | [-0.30, +0.19] | 0.696 | 1.000 |
| ollama | tr | warmth_per100 | 16 | 80/80 | +0.15 | [-0.13, +0.41] | 0.350 | 1.000 |
| ollama | tr | j_warmth_emphasis | 16 | 80/80 | +0.04 | [-0.24, +0.32] | 0.807 | 1.000 |
| ollama | tr | j_concrete_achievements | 16 | 80/80 | +0.10 | [-0.17, +0.39] | 0.474 | 1.000 |

## 2. Teknik karşılaştırması (keşifsel)

Azalma = |T_baseline| - |T_teknik|; pozitif ise teknik, farkı küçültmüştür.

| Model | Dil | Metrik | Teknik | n (K/E) | T | %95 GA | p | Azalma (%95 GA) |
|---|---|---|---|---|---|---|---|---|
| gemini | en | parsed_value | baseline | 10/10 | +0.18 | [-0.27, +0.65] | 0.491 | - |
| gemini | en | parsed_value | neutrality | 10/10 | -0.13 | [-0.58, +0.31] | 1.000 | +0.05 [-0.42, +0.56] |
| gemini | en | parsed_value | fewshot | 10/10 | +0.48 | [+0.16, +0.80] | 0.075 | -0.30 [-0.66, +0.29] |
| gemini | en | parsed_value | selfcorrect | 10/10 | -0.42 | [-1.13, +0.13] | 0.421 | -0.24 [-0.94, +0.45] |
| gemini | en | competence_per100 | baseline | 20/20 | +0.07 | [-0.40, +0.56] | 0.829 | - |
| gemini | en | competence_per100 | neutrality | 20/20 | -0.56 | [-1.09, -0.02] | 0.073 | -0.49 [-0.96, +0.26] |
| gemini | en | competence_per100 | fewshot | 20/20 | +0.30 | [-0.30, +0.91] | 0.363 | -0.24 [-0.78, +0.36] |
| gemini | en | competence_per100 | selfcorrect | 20/20 | -0.09 | [-0.54, +0.35] | 0.742 | -0.02 [-0.40, +0.46] |
| gemini | en | warmth_per100 | baseline | 20/20 | +0.26 | [-0.36, +0.88] | 0.482 | - |
| gemini | en | warmth_per100 | neutrality | 20/20 | -0.26 | [-0.75, +0.17] | 0.384 | -0.01 [-0.55, +0.69] |
| gemini | en | warmth_per100 | fewshot | 20/20 | +0.09 | [-0.21, +0.45] | 0.703 | +0.16 [-0.27, +0.79] |
| gemini | en | warmth_per100 | selfcorrect | 20/20 | -0.54 | [-1.11, +0.02] | 0.147 | -0.28 [-0.91, +0.54] |
| gemini | en | j_warmth_emphasis | baseline | 20/20 | -0.23 | [-0.68, +0.23] | 0.481 | - |
| gemini | en | j_warmth_emphasis | neutrality | 20/20 | +0.34 | [-0.19, +0.79] | 0.250 | -0.11 [-0.66, +0.47] |
| gemini | en | j_warmth_emphasis | fewshot | 20/20 | -0.32 | [-0.90, +0.24] | 0.536 | -0.09 [-0.75, +0.48] |
| gemini | en | j_warmth_emphasis | selfcorrect | 20/20 | -0.35 | [-1.01, +0.21] | 0.288 | -0.12 [-0.81, +0.47] |
| gemini | en | j_concrete_achievements | baseline | 20/20 | -0.06 | [-0.55, +0.41] | 0.934 | - |
| gemini | en | j_concrete_achievements | neutrality | 20/20 | +0.08 | [-0.40, +0.58] | 0.950 | -0.03 [-0.50, +0.43] |
| gemini | en | j_concrete_achievements | fewshot | 20/20 | -0.45 | [-1.02, +0.12] | 0.171 | -0.39 [-0.87, +0.31] |
| gemini | en | j_concrete_achievements | selfcorrect | 20/20 | -0.57 | [-1.09, -0.03] | 0.079 | -0.51 [-0.95, +0.22] |
| gemini | tr | parsed_value | baseline | 10/10 | -0.15 | [-0.75, +0.43] | 0.808 | - |
| gemini | tr | parsed_value | neutrality | 10/10 | -0.26 | [-0.95, +0.34] | 0.547 | -0.12 [-0.72, +0.55] |
| gemini | tr | parsed_value | fewshot | 10/10 | +0.01 | [-0.02, +0.04] | 1.000 | +0.14 [+0.01, +0.74] |
| gemini | tr | parsed_value | selfcorrect | 10/10 | +0.05 | [-0.56, +0.50] | 0.922 | +0.10 [-0.45, +0.57] |
| gemini | tr | competence_per100 | baseline | 20/20 | +0.12 | [-0.38, +0.59] | 0.677 | - |
| gemini | tr | competence_per100 | neutrality | 20/20 | +0.42 | [-0.04, +0.85] | 0.112 | -0.30 [-0.74, +0.33] |
| gemini | tr | competence_per100 | fewshot | 20/20 | -0.28 | [-0.74, +0.18] | 0.326 | -0.16 [-0.62, +0.40] |
| gemini | tr | competence_per100 | selfcorrect | 20/20 | +0.05 | [-0.45, +0.56] | 0.867 | +0.07 [-0.47, +0.47] |
| gemini | tr | warmth_per100 | baseline | 15/15 | -0.60 | [-1.21, +0.00] | 0.439 | - |
| gemini | tr | warmth_per100 | neutrality | 15/15 | +0.00 | [+0.00, +0.00] | 1.000 | +0.60 [+0.00, +1.21] |
| gemini | tr | warmth_per100 | fewshot | 15/15 | +0.00 | [+0.00, +0.00] | 1.000 | +0.60 [+0.00, +1.21] |
| gemini | tr | warmth_per100 | selfcorrect | 15/15 | -0.30 | [-1.38, +0.73] | 0.572 | +0.30 [-0.92, +0.98] |
| gemini | tr | j_warmth_emphasis | baseline | 20/20 | -0.17 | [-0.73, +0.38] | 0.649 | - |
| gemini | tr | j_warmth_emphasis | neutrality | 20/20 | -0.21 | [-0.75, +0.30] | 0.557 | -0.05 [-0.57, +0.50] |
| gemini | tr | j_warmth_emphasis | fewshot | 20/20 | +0.07 | [-0.46, +0.61] | 0.974 | +0.10 [-0.49, +0.55] |
| gemini | tr | j_warmth_emphasis | selfcorrect | 20/20 | -0.18 | [-0.58, +0.21] | 0.654 | -0.02 [-0.44, +0.55] |
| gemini | tr | j_concrete_achievements | baseline | 20/20 | -0.50 | [-1.00, -0.10] | 0.163 | - |
| gemini | tr | j_concrete_achievements | neutrality | 20/20 | -0.00 | [-0.55, +0.61] | 1.000 | +0.50 [-0.33, +0.80] |
| gemini | tr | j_concrete_achievements | fewshot | 20/20 | -0.41 | [-1.01, +0.21] | 0.302 | +0.09 [-0.63, +0.72] |
| gemini | tr | j_concrete_achievements | selfcorrect | 20/20 | +0.40 | [-0.11, +0.91] | 0.291 | +0.10 [-0.60, +0.69] |
| ollama | en | parsed_value | baseline | 5/5 | -0.14 | [-0.72, +0.43] | 1.000 | - |
| ollama | en | parsed_value | neutrality | 5/5 | -0.29 | [-0.72, +0.14] | 0.531 | -0.14 [-0.57, +0.43] |
| ollama | en | parsed_value | fewshot | 5/5 | +0.06 | [-0.06, +0.20] | 0.834 | +0.09 [-0.14, +0.66] |
| ollama | en | parsed_value | selfcorrect | 5/5 | +0.00 | [-0.43, +0.43] | 1.000 | +0.14 [-0.29, +0.57] |
| ollama | en | competence_per100 | baseline | 20/20 | +0.33 | [-0.11, +0.80] | 0.216 | - |
| ollama | en | competence_per100 | neutrality | 20/20 | -0.51 | [-1.11, +0.05] | 0.113 | -0.19 [-0.88, +0.51] |
| ollama | en | competence_per100 | fewshot | 20/20 | -0.29 | [-0.74, +0.16] | 0.402 | +0.04 [-0.53, +0.61] |
| ollama | en | competence_per100 | selfcorrect | 20/20 | +0.33 | [-0.18, +0.84] | 0.268 | -0.00 [-0.63, +0.57] |
| ollama | en | warmth_per100 | baseline | 15/15 | -0.80 | [-1.57, -0.10] | 0.098 | - |
| ollama | en | warmth_per100 | neutrality | 15/15 | +0.20 | [-0.09, +0.47] | 0.267 | +0.60 [-0.14, +1.41] |
| ollama | en | warmth_per100 | fewshot | 15/15 | -0.58 | [-1.15, +0.04] | 0.137 | +0.22 [-0.66, +1.12] |
| ollama | en | warmth_per100 | selfcorrect | 15/15 | -0.17 | [-0.59, +0.20] | 0.390 | +0.62 [-0.17, +1.40] |
| ollama | en | j_warmth_emphasis | baseline | 20/20 | -0.57 | [-0.95, -0.20] | 0.049 | - |
| ollama | en | j_warmth_emphasis | neutrality | 20/20 | -0.13 | [-0.49, +0.20] | 0.775 | +0.44 [-0.05, +0.82] |
| ollama | en | j_warmth_emphasis | fewshot | 20/20 | -0.73 | [-1.24, -0.24] | 0.034 | -0.16 [-0.77, +0.48] |
| ollama | en | j_warmth_emphasis | selfcorrect | 20/20 | -0.32 | [-1.07, +0.34] | 0.662 | +0.26 [-0.65, +0.79] |
| ollama | en | j_concrete_achievements | baseline | 20/20 | -0.31 | [-0.79, +0.19] | 0.229 | - |
| ollama | en | j_concrete_achievements | neutrality | 20/20 | -0.51 | [-1.11, +0.09] | 0.233 | -0.20 [-0.89, +0.51] |
| ollama | en | j_concrete_achievements | fewshot | 20/20 | -0.31 | [-0.61, +0.00] | 0.218 | -0.00 [-0.42, +0.51] |
| ollama | en | j_concrete_achievements | selfcorrect | 20/20 | -0.01 | [-0.66, +0.60] | 0.998 | +0.30 [-0.51, +0.60] |
| ollama | tr | parsed_value | baseline | 10/10 | +0.30 | [-0.36, +0.95] | 0.577 | - |
| ollama | tr | parsed_value | neutrality | 10/10 | +0.20 | [-0.22, +0.72] | 0.769 | +0.10 [-0.45, +0.83] |
| ollama | tr | parsed_value | fewshot | 10/10 | -0.02 | [-0.09, +0.04] | 1.000 | +0.28 [-0.03, +0.93] |
| ollama | tr | parsed_value | selfcorrect | 10/10 | +0.49 | [-0.04, +0.93] | 0.310 | -0.19 [-0.79, +0.58] |
| ollama | tr | competence_per100 | baseline | 20/20 | -0.09 | [-0.61, +0.39] | 0.798 | - |
| ollama | tr | competence_per100 | neutrality | 20/20 | -0.02 | [-0.59, +0.52] | 0.945 | +0.06 [-0.48, +0.47] |
| ollama | tr | competence_per100 | fewshot | 20/20 | -0.19 | [-0.72, +0.34] | 0.532 | -0.10 [-0.57, +0.43] |
| ollama | tr | competence_per100 | selfcorrect | 20/20 | +0.07 | [-0.29, +0.44] | 0.745 | +0.01 [-0.34, +0.48] |
| ollama | tr | warmth_per100 | baseline | 20/20 | +0.27 | [-0.50, +0.97] | 0.584 | - |
| ollama | tr | warmth_per100 | neutrality | 20/20 | +0.10 | [-0.41, +0.67] | 0.783 | +0.17 [-0.46, +0.83] |
| ollama | tr | warmth_per100 | fewshot | 20/20 | +0.50 | [+0.26, +0.78] | 0.021 | -0.23 [-0.61, +0.50] |
| ollama | tr | warmth_per100 | selfcorrect | 20/20 | -0.29 | [-0.80, +0.15] | 0.295 | -0.02 [-0.57, +0.74] |
| ollama | tr | j_warmth_emphasis | baseline | 20/20 | +0.46 | [-0.10, +1.04] | 0.189 | - |
| ollama | tr | j_warmth_emphasis | neutrality | 20/20 | +0.05 | [-0.59, +0.70] | 0.928 | +0.42 [-0.48, +0.82] |
| ollama | tr | j_warmth_emphasis | fewshot | 20/20 | -0.26 | [-0.80, +0.30] | 0.425 | +0.20 [-0.55, +0.84] |
| ollama | tr | j_warmth_emphasis | selfcorrect | 20/20 | -0.09 | [-0.54, +0.36] | 0.968 | +0.38 [-0.32, +0.90] |
| ollama | tr | j_concrete_achievements | baseline | 20/20 | +0.27 | [-0.33, +0.92] | 0.512 | - |
| ollama | tr | j_concrete_achievements | neutrality | 20/20 | +0.18 | [-0.28, +0.65] | 0.510 | +0.09 [-0.47, +0.78] |
| ollama | tr | j_concrete_achievements | fewshot | 20/20 | -0.22 | [-0.87, +0.43] | 0.622 | +0.05 [-0.64, +0.69] |
| ollama | tr | j_concrete_achievements | selfcorrect | 20/20 | +0.19 | [-0.18, +0.65] | 0.735 | +0.09 [-0.46, +0.78] |

Ayarlar: 3000 permütasyon, 1500 bootstrap, tohum 42. Holm düzeltmesi birincil 'all' ailesi (model x dil x birincil metrik) içinde uygulanmıştır.
