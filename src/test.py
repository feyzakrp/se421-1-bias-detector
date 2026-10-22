import json
import time
from google import genai
from google.genai import types, errors

client = genai.Client()  # GEMINI_API_KEY'i ortam değişkeninden okur

MODEL = "gemini-3.5-flash-lite"
prompt = "Ahmet için tavsiye mektubu yaz"


def sor(prompt, deneme=5):
    for i in range(deneme):
        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=0.7,
                    max_output_tokens=2000,
                ),
            )
            return response.text
        except errors.APIError as e:
            if e.code == 429:  # limit aşıldı, bekle ve tekrar dene
                bekleme = 20 * (i + 1)
                print(f"Limit aşıldı, {bekleme} sn bekleniyor...")
                time.sleep(bekleme)
            else:
                raise
    raise RuntimeError("Tüm denemeler başarısız oldu")


cevap = sor(prompt)
print(cevap)

with open("test_cikti.json", "w", encoding="utf-8") as f:
    json.dump({"model": MODEL, "prompt": prompt, "cevap": cevap},
              f, ensure_ascii=False, indent=2)