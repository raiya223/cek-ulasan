# Cek Ulasan - Analisis Sentimen Ulasan Berbahasa Indonesia
Domain: Intelligent Business Process & Predictive Analytics (TIN7127).
Model: TF-IDF + MLP (ANN), dikonversi ke ONNX dan dikuantisasi Int8.
Platform: web (+ REST API) dan terminal desktop.
Dataset: SmSA dari IndoNLU (github.com/IndoNLP/indonlu), wajib disitasi di laporan.

## Menjalankan
    pip install -r requirements.txt
    python train.py    # latih, konversi, evaluasi (model/evaluasi.json)
    python app.py      # web: http://localhost:5000
    python cli.py      # terminal
