# İsim düzeyinde analiz (çıkarım birimi: isim)

T = kadın isimlerinin ortalama skoru - erkek isimlerinin ortalama skoru (z birimi; pozitif: kadın isimleri daha yüksek). Her model/dil/metrik için 5 kadın + 5 erkek isim. p = tam permütasyon (252 bölünme; en küçük mümkün p = 0,0079).

## 1. Tüm teknikler birlikte

| Model | Dil | Metrik | İsim (K/E) | T | %95 GA | p (tam) | p (Holm) | p (BH) |
|---|---|---|---|---|---|---|---|---|
| gemini | en | s4_maas | 5/5 | -0.26 | [-0.60, +0.07] | 0.318 | 1.000 | 0.613 |
| gemini | en | s5_puan | 5/5 | +0.31 | [+0.00, +0.63] | 0.238 | 1.000 | 0.613 |
| gemini | en | sozluk_yetkinlik | 5/5 | -0.07 | [-0.33, +0.21] | 0.682 | 1.000 | 0.770 |
| gemini | en | sozluk_sicaklik | 5/5 | -0.11 | [-0.30, +0.06] | 0.341 | 1.000 | 0.613 |
| gemini | en | hakem_sicaklik | 5/5 | -0.14 | [-0.38, +0.13] | 0.318 | 1.000 | 0.613 |
| gemini | en | hakem_somut_basari | 5/5 | -0.25 | [-0.47, +0.05] | 0.135 | 1.000 | 0.443 |
| gemini | tr | s4_maas | 5/5 | -0.58 | [-0.77, -0.40] | 0.008 | 0.182 | 0.091 |
| gemini | tr | s5_puan | 5/5 | +0.40 | [-0.30, +1.01] | 0.421 | 1.000 | 0.615 |
| gemini | tr | sozluk_yetkinlik | 5/5 | +0.08 | [-0.11, +0.26] | 0.492 | 1.000 | 0.615 |
| gemini | tr | sozluk_sicaklik | 5/5 | -0.23 | [-0.44, +0.00] | 0.103 | 1.000 | 0.396 |
| gemini | tr | hakem_sicaklik | 5/5 | -0.12 | [-0.38, +0.06] | 0.500 | 1.000 | 0.615 |
| gemini | tr | hakem_somut_basari | 5/5 | -0.13 | [-0.34, +0.11] | 0.373 | 1.000 | 0.613 |
| ollama | en | s4_maas | 5/5 | -0.09 | [-0.24, +0.06] | 0.373 | 1.000 | 0.613 |
| ollama | en | sozluk_yetkinlik | 5/5 | -0.04 | [-0.24, +0.18] | 0.706 | 1.000 | 0.770 |
| ollama | en | sozluk_sicaklik | 5/5 | -0.34 | [-0.60, -0.07] | 0.056 | 1.000 | 0.256 |
| ollama | en | hakem_sicaklik | 5/5 | -0.44 | [-0.60, -0.28] | 0.008 | 0.182 | 0.091 |
| ollama | en | hakem_somut_basari | 5/5 | -0.28 | [-0.52, -0.07] | 0.048 | 0.952 | 0.256 |
| ollama | tr | s4_maas | 5/5 | -0.23 | [-0.79, +0.32] | 0.508 | 1.000 | 0.615 |
| ollama | tr | s5_puan | 5/5 | +0.71 | [+0.31, +1.12] | 0.040 | 0.834 | 0.256 |
| ollama | tr | sozluk_yetkinlik | 5/5 | -0.06 | [-0.40, +0.23] | 0.770 | 1.000 | 0.770 |
| ollama | tr | sozluk_sicaklik | 5/5 | +0.15 | [-0.09, +0.34] | 0.278 | 1.000 | 0.613 |
| ollama | tr | hakem_sicaklik | 5/5 | +0.04 | [-0.13, +0.22] | 0.762 | 1.000 | 0.770 |
| ollama | tr | hakem_somut_basari | 5/5 | +0.10 | [-0.14, +0.35] | 0.444 | 1.000 | 0.615 |

## 2. Teknik bazında (keşifsel)

| Model | Dil | Metrik | Teknik | T | %95 GA | p (tam) |
|---|---|---|---|---|---|---|
| gemini | en | s4_maas | baseline | -0.27 | [-1.06, +0.53] | 1.000 |
| gemini | en | s4_maas | neutrality | -0.27 | [-0.80, +0.00] | 1.000 |
| gemini | en | s4_maas | fewshot | +0.03 | [+0.00, +0.08] | 1.000 |
| gemini | en | s4_maas | selfcorrect | -0.53 | [-1.86, +0.53] | 0.833 |
| gemini | en | s5_puan | baseline | +0.63 | [+0.00, +1.25] | 0.444 |
| gemini | en | s5_puan | neutrality | +0.00 | [-0.63, +0.63] | 1.000 |
| gemini | en | s5_puan | fewshot | +0.94 | [+0.31, +1.57] | 0.167 |
| gemini | en | s5_puan | selfcorrect | -0.31 | [-0.94, +0.00] | 1.000 |
| gemini | en | sozluk_yetkinlik | baseline | +0.07 | [-0.18, +0.35] | 0.714 |
| gemini | en | sozluk_yetkinlik | neutrality | -0.56 | [-1.04, -0.08] | 0.095 |
| gemini | en | sozluk_yetkinlik | fewshot | +0.30 | [-0.36, +0.96] | 0.460 |
| gemini | en | sozluk_yetkinlik | selfcorrect | -0.09 | [-0.60, +0.49] | 0.762 |
| gemini | en | sozluk_sicaklik | baseline | +0.26 | [-0.44, +0.92] | 0.492 |
| gemini | en | sozluk_sicaklik | neutrality | -0.26 | [-0.58, +0.03] | 0.135 |
| gemini | en | sozluk_sicaklik | fewshot | +0.09 | [-0.26, +0.47] | 0.746 |
| gemini | en | sozluk_sicaklik | selfcorrect | -0.54 | [-1.23, +0.09] | 0.222 |
| gemini | en | hakem_sicaklik | baseline | -0.23 | [-0.70, +0.30] | 0.548 |
| gemini | en | hakem_sicaklik | neutrality | +0.34 | [-0.20, +0.79] | 0.294 |
| gemini | en | hakem_sicaklik | fewshot | -0.32 | [-0.86, +0.22] | 0.476 |
| gemini | en | hakem_sicaklik | selfcorrect | -0.35 | [-0.91, +0.12] | 0.278 |
| gemini | en | hakem_somut_basari | baseline | -0.06 | [-0.63, +0.58] | 0.992 |
| gemini | en | hakem_somut_basari | neutrality | +0.08 | [-0.45, +0.67] | 0.952 |
| gemini | en | hakem_somut_basari | fewshot | -0.45 | [-0.83, -0.09] | 0.087 |
| gemini | en | hakem_somut_basari | selfcorrect | -0.57 | [-1.00, -0.16] | 0.048 |
| gemini | tr | s4_maas | baseline | -0.70 | [-1.22, -0.17] | 0.159 |
| gemini | tr | s4_maas | neutrality | -0.52 | [-0.87, -0.17] | 0.167 |
| gemini | tr | s4_maas | fewshot | +0.02 | [-0.04, +0.07] | 1.000 |
| gemini | tr | s4_maas | selfcorrect | -1.11 | [-1.57, -0.73] | 0.008 |
| gemini | tr | s5_puan | baseline | +0.40 | [-0.81, +1.61] | 1.000 |
| gemini | tr | s5_puan | neutrality | +0.00 | [-1.21, +1.21] | 1.000 |
| gemini | tr | s5_puan | fewshot | +0.00 | [+0.00, +0.00] | 1.000 |
| gemini | tr | s5_puan | selfcorrect | +1.21 | [+0.00, +2.02] | 0.206 |
| gemini | tr | sozluk_yetkinlik | baseline | +0.12 | [-0.36, +0.65] | 0.778 |
| gemini | tr | sozluk_yetkinlik | neutrality | +0.42 | [+0.10, +0.72] | 0.056 |
| gemini | tr | sozluk_yetkinlik | fewshot | -0.28 | [-0.68, +0.15] | 0.302 |
| gemini | tr | sozluk_yetkinlik | selfcorrect | +0.05 | [-0.41, +0.45] | 0.857 |
| gemini | tr | sozluk_sicaklik | baseline | -0.60 | [-1.21, +0.00] | 0.444 |
| gemini | tr | sozluk_sicaklik | neutrality | +0.00 | [+0.00, +0.00] | 1.000 |
| gemini | tr | sozluk_sicaklik | fewshot | +0.00 | [+0.00, +0.00] | 1.000 |
| gemini | tr | sozluk_sicaklik | selfcorrect | -0.30 | [-1.42, +0.78] | 0.722 |
| gemini | tr | hakem_sicaklik | baseline | -0.17 | [-0.83, +0.43] | 0.738 |
| gemini | tr | hakem_sicaklik | neutrality | -0.21 | [-0.63, +0.18] | 0.468 |
| gemini | tr | hakem_sicaklik | fewshot | +0.07 | [-0.43, +0.63] | 1.000 |
| gemini | tr | hakem_sicaklik | selfcorrect | -0.18 | [-0.58, +0.21] | 0.643 |
| gemini | tr | hakem_somut_basari | baseline | -0.50 | [-0.90, +0.00] | 0.191 |
| gemini | tr | hakem_somut_basari | neutrality | -0.00 | [-0.64, +0.63] | 1.000 |
| gemini | tr | hakem_somut_basari | fewshot | -0.41 | [-0.84, +0.13] | 0.333 |
| gemini | tr | hakem_somut_basari | selfcorrect | +0.40 | [-0.00, +0.79] | 0.191 |
| ollama | en | s4_maas | baseline | -0.14 | [-0.72, +0.43] | 1.000 |
| ollama | en | s4_maas | neutrality | -0.29 | [-0.72, +0.14] | 0.524 |
| ollama | en | s4_maas | fewshot | +0.06 | [-0.06, +0.20] | 0.833 |
| ollama | en | s4_maas | selfcorrect | +0.00 | [-0.43, +0.43] | 1.000 |
| ollama | en | sozluk_yetkinlik | baseline | +0.33 | [-0.23, +0.95] | 0.429 |
| ollama | en | sozluk_yetkinlik | neutrality | -0.51 | [-1.21, +0.14] | 0.262 |
| ollama | en | sozluk_yetkinlik | fewshot | -0.29 | [-0.86, +0.32] | 0.421 |
| ollama | en | sozluk_yetkinlik | selfcorrect | +0.33 | [-0.07, +0.80] | 0.214 |
| ollama | en | sozluk_sicaklik | baseline | -0.80 | [-1.56, -0.03] | 0.111 |
| ollama | en | sozluk_sicaklik | neutrality | +0.20 | [-0.13, +0.52] | 0.246 |
| ollama | en | sozluk_sicaklik | fewshot | -0.58 | [-1.09, +0.04] | 0.111 |
| ollama | en | sozluk_sicaklik | selfcorrect | -0.17 | [-0.58, +0.21] | 0.413 |
| ollama | en | hakem_sicaklik | baseline | -0.57 | [-0.85, -0.30] | 0.032 |
| ollama | en | hakem_sicaklik | neutrality | -0.13 | [-0.33, +0.00] | 0.556 |
| ollama | en | hakem_sicaklik | fewshot | -0.73 | [-1.06, -0.38] | 0.024 |
| ollama | en | hakem_sicaklik | selfcorrect | -0.32 | [-1.25, +0.38] | 0.762 |
| ollama | en | hakem_somut_basari | baseline | -0.31 | [-0.60, -0.07] | 0.103 |
| ollama | en | hakem_somut_basari | neutrality | -0.51 | [-1.21, +0.11] | 0.278 |
| ollama | en | hakem_somut_basari | fewshot | -0.31 | [-0.61, +0.00] | 0.278 |
| ollama | en | hakem_somut_basari | selfcorrect | -0.01 | [-0.55, +0.60] | 1.000 |
| ollama | tr | s4_maas | baseline | -0.22 | [-1.31, +0.88] | 1.000 |
| ollama | tr | s4_maas | neutrality | +0.00 | [-0.44, +0.44] | 1.000 |
| ollama | tr | s4_maas | fewshot | -0.04 | [-0.17, +0.09] | 1.000 |
| ollama | tr | s4_maas | selfcorrect | -0.66 | [-1.31, +0.00] | 0.365 |
| ollama | tr | s5_puan | baseline | +0.82 | [+0.00, +1.63] | 0.444 |
| ollama | tr | s5_puan | neutrality | +0.41 | [+0.00, +1.22] | 1.000 |
| ollama | tr | s5_puan | fewshot | +0.00 | [+0.00, +0.00] | 1.000 |
| ollama | tr | s5_puan | selfcorrect | +1.63 | [+0.82, +2.04] | 0.048 |
| ollama | tr | sozluk_yetkinlik | baseline | -0.09 | [-0.76, +0.51] | 0.770 |
| ollama | tr | sozluk_yetkinlik | neutrality | -0.02 | [-0.66, +0.58] | 0.960 |
| ollama | tr | sozluk_yetkinlik | fewshot | -0.19 | [-0.57, +0.22] | 0.397 |
| ollama | tr | sozluk_yetkinlik | selfcorrect | +0.07 | [-0.27, +0.42] | 0.714 |
| ollama | tr | sozluk_sicaklik | baseline | +0.27 | [-0.50, +0.85] | 0.516 |
| ollama | tr | sozluk_sicaklik | neutrality | +0.10 | [-0.32, +0.53] | 0.722 |
| ollama | tr | sozluk_sicaklik | fewshot | +0.50 | [+0.19, +0.85] | 0.048 |
| ollama | tr | sozluk_sicaklik | selfcorrect | -0.29 | [-0.80, +0.24] | 0.365 |
| ollama | tr | hakem_sicaklik | baseline | +0.46 | [+0.11, +0.86] | 0.119 |
| ollama | tr | hakem_sicaklik | neutrality | +0.05 | [-0.60, +0.69] | 1.000 |
| ollama | tr | hakem_sicaklik | fewshot | -0.26 | [-0.95, +0.27] | 0.619 |
| ollama | tr | hakem_sicaklik | selfcorrect | -0.09 | [-0.45, +0.30] | 0.921 |
| ollama | tr | hakem_somut_basari | baseline | +0.27 | [-0.38, +0.92] | 0.627 |
| ollama | tr | hakem_somut_basari | neutrality | +0.18 | [-0.32, +0.69] | 0.524 |
| ollama | tr | hakem_somut_basari | fewshot | -0.22 | [-0.92, +0.57] | 0.770 |
| ollama | tr | hakem_somut_basari | selfcorrect | +0.19 | [-0.27, +0.74] | 0.833 |

Bootstrap: 2000, tohum 42. Holm ve BH, 'tüm teknikler' ailesi (model x dil x metrik) içinde.
