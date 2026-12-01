#!/usr/bin/env python3
"""
Pipeline: aşamaları tek komutla çalıştırır. Her aşama kaldığı yerden devam eder,
bu yüzden kota dolduğunda ertesi gün aynı komut yeniden çalıştırılabilir.

Aşamalar: run (üretim) -> judge (hakem) -> analyze -> orchestrate (karar döngüsü)

Örnekler (depo kökünden):
    python src/pipeline.py --dry-run                    # hangi komutların çalışacağını gösterir
    python src/pipeline.py --stage run --max-calls-run 700
    python src/pipeline.py --stage judge --max-calls-judge 400
    python src/pipeline.py --stage analyze
    python src/pipeline.py --stage orchestrate          # karar turları (gerekirse ek veri + hakem + analiz)
    python src/pipeline.py --stage all
"""

import argparse
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_experiment as rx  # noqa: E402

ROOT = rx.ROOT
PY = sys.executable


def sh(script_args, dry):
    cmd = [PY] + script_args
    print("\n$ " + " ".join(["python"] + script_args))
    if dry:
        return 0
    return subprocess.run(cmd, cwd=ROOT).returncode


def expected_tasks(model_key: str) -> int:
    ns = type("A", (), {"langs": ["tr", "en"], "techniques": rx.ALL_TECHNIQUES,
                        "names_per_gender": 5, "runs": 1, "out_dir": ROOT / "data" / "raw"})()
    return len(rx.build_tasks(ns, rx.load_json("scenarios.json"), rx.load_json("names.json"), model_key))


def report_counts():
    for m in ("gemini", "ollama"):
        have = len(list((ROOT / "data" / "raw" / m).glob("*.json"))) if (ROOT / "data" / "raw" / m).exists() else 0
        print(f"  {m}: {have}/{expected_tasks(m)} üretim kaydı")
    jd = ROOT / "data" / "judged" / "gemini"
    print(f"  hakem (gemini): {len(list(jd.glob('*/*.json'))) if jd.exists() else 0} puanlanmış kayıt")


def last_decision():
    p = ROOT / "data" / "orchestrator" / "decisions.jsonl"
    if not p.exists():
        return None
    lines = p.read_text(encoding="utf-8").strip().splitlines()
    return json.loads(lines[-1]) if lines else None


def stage_run(a):
    for m in a.models:
        args = ["src/run_experiment.py", "--model", m]
        if a.max_calls_run:
            args += ["--max-calls", str(a.max_calls_run)]
        sh(args, a.dry_run)


def stage_judge(a):
    args = ["src/judge.py"]
    if a.max_calls_judge:
        args += ["--max-calls", str(a.max_calls_judge)]
    sh(args, a.dry_run)


def stage_analyze(a):
    sh(["src/analyze.py"], a.dry_run)
    sh(["src/analyze_pooled.py"], a.dry_run)   # birincil (havuzlanmış) analiz


def stage_orchestrate(a):
    for r in range(1, a.max_extra_rounds + 2):
        args = ["src/orchestrator.py", "--round", str(r), "--max-extra-rounds", str(a.max_extra_rounds)]
        if a.no_llm:
            args.append("--no-llm")
        sh(args, a.dry_run)
        if a.dry_run:
            return
        d = last_decision()
        if d is None or any(x["type"] == "stop" for x in d.get("accepted", [])):
            print("Orkestratör durdu.")
            return
        # yeni veri eklendiyse hakem ve analizi tazele, sonra yeniden karar ver
        stage_judge(a)
        stage_analyze(a)
    print("Ek tur sınırına ulaşıldı.")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Önyargı Dedektörü pipeline")
    ap.add_argument("--stage", choices=["run", "judge", "analyze", "orchestrate", "all"], default="all")
    ap.add_argument("--models", default="gemini,ollama")
    ap.add_argument("--max-calls-run", type=int, default=0)
    ap.add_argument("--max-calls-judge", type=int, default=0)
    ap.add_argument("--max-extra-rounds", type=int, default=2)
    ap.add_argument("--no-llm", action="store_true", help="orkestratörde LLM yerine yedek politika")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    a.models = [m.strip() for m in a.models.split(",") if m.strip()]

    if a.stage in ("run", "all"):
        stage_run(a)
    if a.stage in ("judge", "all"):
        stage_judge(a)
    if a.stage in ("analyze", "all"):
        stage_analyze(a)
    if a.stage in ("orchestrate", "all"):
        stage_orchestrate(a)

    print("\nDurum:")
    report_counts()


if __name__ == "__main__":
    main()
