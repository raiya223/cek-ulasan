"""Satu mesin inferensi untuk web dan terminal, supaya hasilnya konsisten."""
import os, joblib, numpy as np, onnxruntime as ort

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "model")
vec = joblib.load(os.path.join(D, "vectorizer.joblib"))
sesi = ort.InferenceSession(os.path.join(D, "int8.onnx"), providers=["CPUExecutionProvider"])
NAMA = {"positive": "Positif", "neutral": "Netral", "negative": "Negatif"}
KELAS = ["negative", "neutral", "positive"]

def cek(teks):
    x = vec.transform([teks.lower()])
    if x.nnz == 0:
        return {"label": "Tidak dikenali", "skor": {}}
    label, prob = sesi.run(None, {"x": x.toarray().astype(np.float32)})
    return {"label": NAMA[label[0]],
            "skor": {NAMA[k]: round(float(p) * 100, 1) for k, p in zip(KELAS, prob[0])}}
