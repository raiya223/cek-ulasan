from engine import cek
print("Cek sentimen ulasan. Kosongkan lalu Enter untuk keluar.")
while (t := input("\nUlasan: ").strip()):
    h = cek(t)
    print("Hasil :", h["label"])
    for k, v in h["skor"].items():
        print(f"  {k:8} {v:5.1f}%")
