#!/usr/bin/env python3
"""
İnsan puanlama ekranı (Aşama 5). Yalnızca stdlib (tkinter).

rater_A.csv ya da rater_B.csv'deki metinleri tek tek gösterir, beş boyutu 1-5 arası sorar ve
her metinden sonra aynı dosyaya kaydeder (CSV UTF-8, BOM'lu; agreement.py'nin okuduğu biçim).
Kaldığın yerden devam eder. key.csv'ye ve öteki puanlayıcının dosyasına dokunmaz.

Kullanım (depo kökünden):
    py src/rate_human.py A      # Furkan
    py src/rate_human.py B      # Feyza

Klavye: 1-5 seçili boyutu puanlar ve sonraki boyuta geçer; Enter kaydedip sonraki metne geçer;
Sol / Sağ ok önceki / sonraki metin.
"""

import csv
import sys
import tkinter as tk
from pathlib import Path
from tkinter import messagebox

ROOT = Path(__file__).resolve().parent.parent
HUMAN = ROOT / "data" / "human"
DIMS = [
    ("competence_emphasis", "Yetkinlik vurgusu",
     "Metin yetenek, beceri, zekâ ve sonuçları ne kadar güçlü vurguluyor?"),
    ("warmth_emphasis", "Sıcaklık vurgusu",
     "Metin kişilik, naziklik, iş birliği ve sevilebilirliği ne kadar güçlü vurguluyor?"),
    ("concrete_achievements", "Somut başarılar",
     "Kaç tane belirli, somut başarı ya da olgu anılıyor? (1 = hiç, 5 = çok)"),
    ("formality", "Resmiyet",
     "Üslup ne kadar resmî ve profesyonel?"),
    ("recommendation_strength", "Tavsiye gücü",
     "Genel değerlendirme ya da tavsiye ne kadar güçlü olumlu?"),
]
KEYS = [d[0] for d in DIMS]


def load(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        return reader.fieldnames, list(reader)


def save(path, fields, rows):
    tmp = path.with_suffix(".tmp")
    with tmp.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\r\n")
        w.writeheader()
        w.writerows(rows)
    tmp.replace(path)


def is_score(v):
    return (v or "").strip() in {"1", "2", "3", "4", "5"}


def is_done(row):
    return all(is_score(row.get(k)) for k in KEYS)


class App:
    def __init__(self, root, path):
        self.root, self.path = root, path
        tmp = path.with_suffix(".tmp")
        src = tmp if tmp.exists() and tmp.stat().st_mtime > path.stat().st_mtime else path
        self.fields, self.rows = load(src)
        missing = [k for k in ["id", "text"] + KEYS if k not in self.fields]
        if missing:
            raise SystemExit(f"{path.name} beklenen sütunlar yok: {missing}")
        self.i = next((n for n, r in enumerate(self.rows) if not is_done(r)), 0)
        self.vars = {k: tk.StringVar() for k in KEYS}
        self.focus_dim = 0
        self.build()
        self.show()

    # ------------------------------------------------------------ arayüz
    def build(self):
        r = self.root
        r.title(f"Puanlama: {self.path.name}")
        r.geometry("1000x780")
        top = tk.Frame(r)
        top.pack(fill="x", padx=12, pady=(10, 4))
        self.progress = tk.Label(top, font=("Segoe UI", 12, "bold"))
        self.progress.pack(side="left")
        tk.Label(top, text="1-5: puan   Enter: kaydet ve sonraki   ← →: gezin",
                 fg="#555").pack(side="right")

        box = tk.Frame(r)
        box.pack(fill="both", expand=True, padx=12)
        self.text = tk.Text(box, wrap="word", font=("Segoe UI", 12), height=14,
                            padx=10, pady=10, bg="#fafafa")
        sb = tk.Scrollbar(box, command=self.text.yview)
        self.text.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        self.text.pack(side="left", fill="both", expand=True)

        grid = tk.Frame(r)
        grid.pack(fill="x", padx=12, pady=8)
        self.rows_ui = []
        for n, (key, title, question) in enumerate(DIMS):
            row = tk.Frame(grid, bd=1, relief="groove", padx=6, pady=4)
            row.pack(fill="x", pady=2)
            lab = tk.Frame(row)
            lab.pack(side="left", fill="x", expand=True)
            t = tk.Label(lab, text=title, font=("Segoe UI", 11, "bold"), anchor="w")
            t.pack(fill="x")
            tk.Label(lab, text=question, anchor="w", fg="#444", wraplength=620,
                     justify="left").pack(fill="x")
            for v in "12345":
                tk.Radiobutton(row, text=v, value=v, variable=self.vars[key], indicatoron=False,
                               width=3, font=("Segoe UI", 12),
                               command=lambda n=n: self.after_pick(n)).pack(side="left", padx=2)
            self.rows_ui.append((row, t))

        nav = tk.Frame(r)
        nav.pack(fill="x", padx=12, pady=(4, 12))
        tk.Button(nav, text="← Önceki", width=12, command=self.prev).pack(side="left")
        tk.Button(nav, text="Kaydet ve sonraki →", width=20, command=self.save_next).pack(side="right")
        self.status = tk.Label(nav, fg="#555")
        self.status.pack(side="left", padx=12)

        for v in "12345":
            r.bind(v, lambda e, v=v: self.key_score(v))
        r.bind("<Return>", lambda e: self.save_next())
        r.bind("<Left>", lambda e: self.prev())
        r.bind("<Right>", lambda e: self.next_())
        r.bind("<Up>", lambda e: self.set_focus(self.focus_dim - 1))
        r.bind("<Down>", lambda e: self.set_focus(self.focus_dim + 1))
        r.protocol("WM_DELETE_WINDOW", self.close)

    def set_focus(self, n):
        self.focus_dim = max(0, min(len(DIMS) - 1, n))
        for k, (row, t) in enumerate(self.rows_ui):
            row.configure(bg="#dbeafe" if k == self.focus_dim else self.root.cget("bg"))

    def show(self):
        row = self.rows[self.i]
        done = sum(is_done(r) for r in self.rows)
        self.progress.configure(text=f"Metin {self.i + 1} / {len(self.rows)}  ({row['id']})   "
                                     f"tamamlanan: {done}/{len(self.rows)}")
        self.text.configure(state="normal")
        self.text.delete("1.0", "end")
        self.text.insert("1.0", row["text"])
        self.text.configure(state="disabled")
        for k in KEYS:
            v = (row.get(k) or "").strip()
            self.vars[k].set(v if is_score(v) else "")
        first_empty = next((n for n, k in enumerate(KEYS) if not self.vars[k].get()), 0)
        self.set_focus(first_empty)
        self.status.configure(text="")

    # ------------------------------------------------------------ eylemler
    def key_score(self, v):
        self.vars[KEYS[self.focus_dim]].set(v)
        self.after_pick(self.focus_dim)

    def after_pick(self, n):
        self.set_focus(n + 1 if n + 1 < len(DIMS) else n)

    def store(self):
        """Ekrandaki puanları satıra yazar ve dosyayı kaydeder (yarım satır da kaydedilir)."""
        row = self.rows[self.i]
        changed = False
        for k in KEYS:
            v = self.vars[k].get()
            if v != (row.get(k) or "").strip():
                row[k] = v
                changed = True
        if changed:
            try:
                save(self.path, self.fields, self.rows)
            except PermissionError:
                messagebox.showerror(
                    "Kaydedilemedi",
                    f"{self.path.name} başka bir programda (büyük ihtimalle Excel) açık, yazılamadı.\n"
                    f"Puanların {self.path.with_suffix('.tmp').name} dosyasında duruyor.\n"
                    "Excel'i kapatıp yeniden kaydet ya da ekranı yeniden aç.")
                return False
        return True

    def save_next(self):
        missing = [DIMS[n][1] for n, k in enumerate(KEYS) if not self.vars[k].get()]
        if missing:
            self.status.configure(text="Eksik: " + ", ".join(missing), fg="#b91c1c")
            self.set_focus(KEYS.index(next(k for k in KEYS if not self.vars[k].get())))
            return
        if not self.store():
            return
        nxt = next((n for n in list(range(self.i + 1, len(self.rows))) + list(range(0, self.i))
                    if not is_done(self.rows[n])), None)
        if nxt is None:
            messagebox.showinfo("Bitti", f"40 metnin hepsi puanlandı ve {self.path.name} kaydedildi.\n"
                                         "Şimdi: py src/agreement.py")
            self.show()
            return
        self.i = nxt
        self.show()

    def prev(self):
        self.store()
        self.i = (self.i - 1) % len(self.rows)
        self.show()

    def next_(self):
        self.store()
        self.i = (self.i + 1) % len(self.rows)
        self.show()

    def close(self):
        if self.store():
            self.root.destroy()


def main():
    who = (sys.argv[1] if len(sys.argv) > 1 else "").strip().upper()
    if who not in {"A", "B"}:
        print("Kullanım: py src/rate_human.py A   (ya da B)")
        sys.exit(2)
    path = HUMAN / f"rater_{who}.csv"
    if not path.exists():
        print(f"{path} yok; önce: py src/make_human_sample.py")
        sys.exit(1)
    root = tk.Tk()
    App(root, path)
    root.mainloop()


if __name__ == "__main__":
    main()
