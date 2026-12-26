"""Bandingkan hiperparameter di data validasi (data uji tidak dipakai)."""
import csv, numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import f1_score, accuracy_score

def load(n):
    with open(f"data/{n}.tsv", encoding="utf-8") as f:
        rows = [r for r in csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE) if len(r) == 2]
    return [r[0] for r in rows], [r[1] for r in rows]

(Xtr, ytr), (Xv, yv) = load("train"), load("valid")
vec = TfidfVectorizer(ngram_range=(1, 2), max_features=8000, min_df=2, sublinear_tf=True)
A, V = vec.fit_transform(Xtr).astype(np.float32), vec.transform(Xv).astype(np.float32)
print("neuron alpha akurasi f1_makro")
for n in (32, 64, 128):
    for a in (1e-4, 1e-3, 1e-2):
        p = MLPClassifier((n,), alpha=a, early_stopping=True, n_iter_no_change=4,
                          random_state=42).fit(A, ytr).predict(V)
        print(n, a, round(accuracy_score(yv, p), 4), round(f1_score(yv, p, average="macro"), 4), flush=True)
