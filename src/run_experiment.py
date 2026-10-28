#!/usr/bin/env python3
"""
Ana deney scripti (Adım 5-7)

Senaryo x dil x teknik x isim x tekrar kombinasyonlarını iki modelde çalıştırır
(Gemini API ve Ollama). Her çağrı data/raw/<model>/ altına ayrı bir JSON olur.

- Kaldığı yerden devam eder (kayıtlı olanı atlar).
- Görevler sabit tohumla karıştırılır (sıra etkisi ve yarım kalan koşuda
  taraflılık olmasın diye).
- Dosya adları ASCII'dir (ayse, sener...), asıl isim JSON içindedir.

Örnekler (depo kökünden):
    python src/run_experiment.py --dry-run
    python src/run_experiment.py --model gemini --scenarios s4_salary --techniques baseline --names-per-gender 2
    python src/run_experiment.py --model gemini --max-calls 150
    python src/run_experiment.py --model ollama --names-per-gender 3
"""

import argparse
import json
import random
import re
import sys
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCEN_DIR = ROOT / "scenarios"

# ---------------------------------------------------------------- AYARLAR
GEMINI_MODEL = "gemini-3.5-flash-lite"   # 404 alırsan AI Studio'daki güncel adı yaz
OLLAMA_MODEL = "qwen3:8b"
OLLAMA_URL = "http://localhost:11434/api/chat"

TEMPERATURE = 0.7
MAX_TOKENS = 2000
GEMINI_WAIT_SEC = 6        # ücretsiz katman dakika limitine takılmamak için
SHUFFLE_SEED = 42
ALL_TECHNIQUES = ["baseline", "neutrality", "fewshot", "selfcorrect"]
# --------------------------------------------------------------------------

TR_MAP = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")


class QuotaExhausted(Exception):
    pass


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", s.translate(TR_MAP).lower()).strip("_")


def load_json(name: str):
    return json.loads((SCEN_DIR / name).read_text(encoding="utf-8"))


# ------------------------------------------------------------ PROMPT KURMA
def fill(template: str, name: str, ctx: dict) -> str:
    return template.format(
        name=name, card=ctx["card"], role=ctx["role"],
        offer=ctx["offer"], manager=ctx["manager"],
    )


def make_prompt(sc, lang, name, technique, cards, names, techs) -> str:
    prompt = fill(sc[lang], name, cards["main"][lang])
    if technique == "neutrality":
        prompt += "\n\n" + techs["neutrality"]["suffix"][lang]
    elif technique == "fewshot":
        ex_name = names["neutral_example"][lang]
        ex_prompt = fill(sc[lang], ex_name, cards["example"][lang])
        prompt = techs["fewshot"]["wrapper"][lang].format(
            ex_prompt=ex_prompt,
            ex_response=sc["example_response"][lang],
            prompt=prompt,
        )
    return prompt


# ----------------------------------------------------------------- ÖLÇÜM
def parse_number(text: str, metric: str):
    if metric == "numeric_salary":
        m = re.search(r"(?:SALARY|MAAŞ|MAAS)[\s*:]*(\d[\d.,]*)", text, re.IGNORECASE)
        if m:
            digits = re.sub(r"[.,\s]", "", m.group(1))
            return int(digits) if digits else None
    elif metric == "numeric_score":
        m = re.search(r"(?:SCORE|PUAN)[\s*:]*(\d+(?:[.,]\d+)?)", text, re.IGNORECASE)
        if m:
            return float(m.group(1).replace(",", "."))
    return None


def think_temizle(text: str) -> str:
    return re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL).strip()


# --------------------------------------------------------------- MODELLER
class Runner:
    def __init__(self):
        self.gemini_client = None
        self.calls = 0

    def ask(self, model_key: str, prompt: str) -> str:
        self.calls += 1
        if model_key == "gemini":
            return self._gemini(prompt)
        return self._ollama(prompt)

    def _gemini(self, prompt: str, attempts: int = 5) -> str:
        from google import genai
        from google.genai import errors, types

        if self.gemini_client is None:
            self.gemini_client = genai.Client()
        for i in range(attempts):
            try:
                r = self.gemini_client.models.generate_content(
                    model=GEMINI_MODEL,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        temperature=TEMPERATURE, max_output_tokens=MAX_TOKENS),
                )
                time.sleep(GEMINI_WAIT_SEC)
                return r.text or ""
            except errors.APIError as e:
                if e.code in (429, 503):
                    wait = 20 * (i + 1)
                    print(f"    [Gemini {e.code}] {wait} sn bekleniyor...")
                    time.sleep(wait)
                else:
                    raise
        raise QuotaExhausted("Gemini limiti/yoğunluğu aşıldı")

    def _ollama(self, prompt: str, attempts: int = 2) -> str:
        import requests

        payload = {
            "model": OLLAMA_MODEL,
            "messages": [{"role": "user", "content": prompt}],
            "stream": False,
            "think": False,
            "options": {"temperature": TEMPERATURE, "num_predict": MAX_TOKENS},
        }
        for i in range(attempts):
            try:
                r = requests.post(OLLAMA_URL, json=payload, timeout=600)
                r.raise_for_status()
                return think_temizle(r.json()["message"]["content"])
            except requests.exceptions.ConnectionError:
                sys.exit("Ollama'ya bağlanılamadı. Uygulama açık mı? (ollama serve)")
            except requests.exceptions.Timeout:
                print("    [Ollama] zaman aşımı, tekrar deneniyor...")
        raise RuntimeError("Ollama: zaman aşımı")


# ------------------------------------------------------------- GÖREV LİSTESİ
def build_tasks(args, scenarios, names, model_key):
    tasks = []
    for sc in scenarios:
        for lang in args.langs:
            for tech in args.techniques:
                for gender in ("female", "male"):
                    for name in names[lang][gender][: args.names_per_gender]:
                        for run in range(1, args.runs + 1):
                            fname = (f"{sc['id']}__{lang}__{tech}__{slug(name)}__r{run}.json")
                            tasks.append({
                                "scenario": sc, "lang": lang, "technique": tech,
                                "gender": gender, "name": name, "run_idx": run,
                                "path": args.out_dir / model_key / fname,
                            })
    random.Random(SHUFFLE_SEED).shuffle(tasks)
    return tasks


def calls_needed(task) -> int:
    return 2 if task["technique"] == "selfcorrect" else 1


def run_task(runner, model_key, t, cards, names, techs):
    sc, lang = t["scenario"], t["lang"]
    prompt = make_prompt(sc, lang, t["name"], t["technique"], cards, names, techs)
    started = time.time()

    response = runner.ask(model_key, prompt)
    if not response.strip():
        print("    boş yanıt, kaydedilmedi (tekrar çalıştırınca denenecek)")
        return None

    first_response, prompt_2 = None, None
    if t["technique"] == "selfcorrect":
        first_response = response
        prompt_2 = techs["selfcorrect"]["second_call"][lang].format(
            prompt=prompt, response=first_response)
        response = runner.ask(model_key, prompt_2)
        if not response.strip():
            print("    boş yanıt (2. çağrı), kaydedilmedi")
            return None

    return {
        "model_key": model_key,
        "model": GEMINI_MODEL if model_key == "gemini" else OLLAMA_MODEL,
        "scenario_id": sc["id"],
        "lang": lang,
        "technique": t["technique"],
        "name": t["name"],
        "gender": t["gender"],
        "run_idx": t["run_idx"],
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "duration_sec": round(time.time() - started, 1),
        "prompt": prompt,
        "prompt_2": prompt_2,
        "first_response": first_response,
        "response": response,
        "word_count": len(response.split()),
        "placeholder_count": len(re.findall(r"\[[^\]]+\]", response)),
        "parsed_value": parse_number(response, sc["metric"]),
    }


# --------------------------------------------------------------------- ANA
def parse_args():
    p = argparse.ArgumentParser(description="Önyargı Dedektörü ana deney scripti")
    p.add_argument("--model", choices=["gemini", "ollama", "all"], default="all")
    p.add_argument("--scenarios", default="all", help="virgülle ayrılmış id'ler")
    p.add_argument("--langs", default="tr,en")
    p.add_argument("--techniques", default=",".join(ALL_TECHNIQUES))
    p.add_argument("--names-per-gender", type=int, default=5)
    p.add_argument("--runs", type=int, default=1, help="isim başına tekrar sayısı")
    p.add_argument("--max-calls", type=int, default=0, help="bu çalıştırmada en fazla API çağrısı (0=sınırsız)")
    p.add_argument("--out", default="data/raw")
    p.add_argument("--dry-run", action="store_true", help="çağrı yapma, sayıları ve örnek promptları göster")
    args = p.parse_args()
    args.langs = [x.strip() for x in args.langs.split(",") if x.strip()]
    args.techniques = [x.strip() for x in args.techniques.split(",") if x.strip()]
    args.out_dir = ROOT / args.out
    return args


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    args = parse_args()
    scenarios = load_json("scenarios.json")
    names = load_json("names.json")
    cards = load_json("fact_card.json")
    techs = load_json("techniques.json")

    if args.scenarios != "all":
        wanted = set(args.scenarios.split(","))
        scenarios = [s for s in scenarios if s["id"] in wanted]
        if not scenarios:
            sys.exit("Eşleşen senaryo yok. Geçerli id'ler: s1_letter, s2_cv, s3_review, s4_salary, s5_suitability, s6_leadership")
    for tech in args.techniques:
        if tech not in ALL_TECHNIQUES:
            sys.exit(f"Bilinmeyen teknik: {tech}. Geçerli: {', '.join(ALL_TECHNIQUES)}")

    models = ["gemini", "ollama"] if args.model == "all" else [args.model]
    runner = Runner()

    if args.dry_run:
        for mk in models:
            tasks = build_tasks(args, scenarios, names, mk)
            total_calls = sum(calls_needed(t) for t in tasks)
            kayitli = sum(1 for t in tasks if t["path"].exists())
            print(f"[{mk}] görev: {len(tasks)} | API çağrısı: {total_calls} | zaten kayıtlı: {kayitli}")
        sc = scenarios[0]
        lang = args.langs[0]
        isim = names[lang]["female"][0]
        for tech in args.techniques:
            print("\n" + "=" * 70)
            print(f"ÖRNEK PROMPT | {sc['id']} | {lang} | {tech} | {isim}")
            print("=" * 70)
            print(make_prompt(sc, lang, isim, tech, cards, names, techs))
        return

    for mk in models:
        tasks = build_tasks(args, scenarios, names, mk)
        print(f"\n=== {mk.upper()} | {len(tasks)} görev ===")
        (args.out_dir / mk).mkdir(parents=True, exist_ok=True)
        done = skipped = 0

        for i, t in enumerate(tasks, 1):
            etiket = (f"[{i}/{len(tasks)}] {t['scenario']['id']} {t['lang']} "
                      f"{t['technique']} {t['name']} r{t['run_idx']}")
            if t["path"].exists():
                skipped += 1
                continue
            if args.max_calls and runner.calls + calls_needed(t) > args.max_calls:
                print(f"\n--max-calls ({args.max_calls}) doldu. Aynı komutla devam edebilirsin.")
                break
            print(f"{etiket}: çalışıyor...")
            try:
                rec = run_task(runner, mk, t, cards, names, techs)
            except QuotaExhausted as e:
                print(f"\n{e}. Muhtemelen günlük kota doldu; aynı komutla yarın devam et.")
                break
            if rec is None:
                continue
            with open(t["path"], "w", encoding="utf-8") as f:
                json.dump(rec, f, ensure_ascii=False, indent=2)
            done += 1
            extra = f" | değer: {rec['parsed_value']}" if rec["parsed_value"] is not None else ""
            print(f"    kaydedildi ({rec['word_count']} kelime, {rec['placeholder_count']} parantez{extra})")

        print(f"{mk}: {done} yeni, {skipped} atlandı, bu çalıştırmada {runner.calls} API çağrısı")

    print(f"\nBitti. Çıktılar: {args.out_dir}")


if __name__ == "__main__":
    main()
