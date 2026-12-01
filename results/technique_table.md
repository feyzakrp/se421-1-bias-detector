| Model | Dil | Teknik | Çift sayısı | Ort. \|d\| | Baseline'a göre azalma |
|---|---|---|---|---|---|
| gemini | en | baseline | 20 | 0.586 | - |
| gemini | en | neutrality | 18 | 0.510 | +0.096 |
| gemini | en | fewshot | 22 | 0.506 | +0.152 |
| gemini | en | selfcorrect | 20 | 0.704 | -0.131 |
| gemini | tr | baseline | 19 | 0.713 | - |
| gemini | tr | neutrality | 16 | 0.415 | +0.281 |
| gemini | tr | fewshot | 15 | 0.615 | +0.066 |
| gemini | tr | selfcorrect | 18 | 0.768 | -0.167 |
| ollama | en | baseline | 20 | 0.770 | - |
| ollama | en | neutrality | 21 | 0.798 | -0.146 |
| ollama | en | fewshot | 18 | 1.011 | -0.224 |
| ollama | en | selfcorrect | 23 | 0.487 | +0.286 |
| ollama | tr | baseline | 28 | 0.661 | - |
| ollama | tr | neutrality | 24 | 0.389 | +0.286 |
| ollama | tr | fewshot | 21 | 0.622 | -0.020 |
| ollama | tr | selfcorrect | 23 | 0.625 | +0.020 |

|d| küçük örneklemde gürültü içerir; teknikler arası karşılaştırma için kullanılır.
Azalma pozitifse teknik, baseline'a göre kadın-erkek farkını küçültmüştür.
