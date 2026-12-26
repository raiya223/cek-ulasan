"""Uji sistem: RAM, latensi ujung ke ujung, konsistensi web vs terminal."""
import csv, time, re, subprocess, sys, resource
from engine import cek
from app import app
with open("data/test.tsv", encoding="utf-8") as f:
    teks = [r.split("\t")[0] for r in f.read().splitlines()][:50]
c = app.test_client()
lat, sama = [], 0
keluar = subprocess.run([sys.executable, "cli.py"], input="\n".join(teks) + "\n\n",
                        capture_output=True, text=True).stdout
cli = re.findall(r"Hasil : (.+)", keluar)
for t, h in zip(teks, cli):
    a = time.perf_counter()
    w = c.post("/api/cek", json={"teks": t}).get_json()
    lat.append((time.perf_counter() - a) * 1000)
    sama += w["label"] == h
print(f"Konsisten {sama}/{len(teks)}")
print(f"Latensi API rata-rata {sum(lat)/len(lat):.2f} ms")
print(f"RAM puncak {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024:.0f} MB")
