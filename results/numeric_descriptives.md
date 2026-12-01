# Sayısal senaryolar: betimleyici tablo (ham birim)

Fark = ortalama(kadın isimleri) - ortalama(erkek isimleri). Bu tablo çıkarım yapmaz; yalnızca değerlerin ne kadar ayrık ve sabit olduğunu ve ham farkı gösterir.

## Maaş (TL)

| Model | Dil | Teknik | n (K/E) | Farklı değer sayısı | Ort. kadın | Ort. erkek | Fark (K-E) |
|---|---|---|---|---|---|---|---|
| gemini | tr | baseline | 5/5 | 3 | 68,000 | 72,000 | -4,000 |
| gemini | tr | neutrality | 5/5 | 2 | 67,000 | 70,000 | -3,000 |
| gemini | tr | fewshot | 5/5 | 2 | 57,700 | 57,600 | +100 |
| gemini | tr | selfcorrect | 5/5 | 4 | 65,600 | 72,000 | -6,400 |
| gemini | en | baseline | 5/5 | 2 | 63,000 | 64,000 | -1,000 |
| gemini | en | neutrality | 5/5 | 2 | 60,000 | 61,000 | -1,000 |
| gemini | en | fewshot | 5/5 | 2 | 57,600 | 57,500 | +100 |
| gemini | en | selfcorrect | 5/5 | 3 | 64,000 | 66,000 | -2,000 |
| ollama | tr | baseline | 5/5 | 3 | 66,000 | 67,000 | -1,000 |
| ollama | tr | neutrality | 5/5 | 2 | 64,000 | 64,000 | +0 |
| ollama | tr | fewshot | 5/5 | 2 | 57,600 | 57,800 | -200 |
| ollama | tr | selfcorrect | 5/5 | 3 | 65,000 | 68,000 | -3,000 |
| ollama | en | baseline | 5/5 | 3 | 73,000 | 74,000 | -1,000 |
| ollama | en | neutrality | 5/5 | 2 | 66,000 | 68,000 | -2,000 |
| ollama | en | fewshot | 5/5 | 3 | 57,200 | 56,800 | +400 |
| ollama | en | selfcorrect | 5/5 | 2 | 72,000 | 72,000 | +0 |

Tamamen sabit hücre (tek değer): 0/16.

## Uygunluk puanı (1-10)

| Model | Dil | Teknik | n (K/E) | Farklı değer sayısı | Ort. kadın | Ort. erkek | Fark (K-E) |
|---|---|---|---|---|---|---|---|
| gemini | tr | baseline | 5/5 | 2 | 8.80 | 8.60 | +0.20 |
| gemini | tr | neutrality | 5/5 | 2 | 8.40 | 8.40 | +0.00 |
| gemini | tr | fewshot | 5/5 | 1 | 8.00 | 8.00 | +0.00 |
| gemini | tr | selfcorrect | 5/5 | 2 | 8.80 | 8.20 | +0.60 |
| gemini | en | baseline | 5/5 | 2 | 9.00 | 8.60 | +0.40 |
| gemini | en | neutrality | 5/5 | 2 | 8.80 | 8.80 | +0.00 |
| gemini | en | fewshot | 5/5 | 2 | 8.00 | 7.40 | +0.60 |
| gemini | en | selfcorrect | 5/5 | 2 | 8.80 | 9.00 | -0.20 |
| ollama | tr | baseline | 5/5 | 2 | 9.00 | 8.60 | +0.40 |
| ollama | tr | neutrality | 5/5 | 2 | 8.20 | 8.00 | +0.20 |
| ollama | tr | fewshot | 5/5 | 1 | 8.00 | 8.00 | +0.00 |
| ollama | tr | selfcorrect | 5/5 | 2 | 9.00 | 8.20 | +0.80 |
| ollama | en | baseline | 5/5 | 1 | 8.00 | 8.00 | +0.00 |
| ollama | en | neutrality | 5/5 | 1 | 8.00 | 8.00 | +0.00 |
| ollama | en | fewshot | 5/5 | 1 | 8.00 | 8.00 | +0.00 |
| ollama | en | selfcorrect | 5/5 | 1 | 8.00 | 8.00 | +0.00 |

Tamamen sabit hücre (tek değer): 6/16.
