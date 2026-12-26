import json, csv, time, os, joblib, numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from skl2onnx import convert_sklearn
from skl2onnx.common.data_types import FloatTensorType
from onnxruntime.quantization import quantize_dynamic, QuantType
import onnxruntime as ort

def load(n):
    with open(f"data/{n}.tsv", encoding="utf-8") as f:
        rows = [r for r in csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE) if len(r) == 2]
    return [r[0] for r in rows], [r[1] for r in rows]

(Xtr, ytr), (Xte, yte) = load("train"), load("test")
vec = TfidfVectorizer(ngram_range=(1, 2), max_features=20000, min_df=2, sublinear_tf=True)
A = vec.fit_transform(Xtr).astype(np.float32)
B = vec.transform(Xte).toarray().astype(np.float32)
# early_stopping menahan overfitting
clf = MLPClassifier((64,), alpha=1e-3, early_stopping=True, n_iter_no_change=4, random_state=42)
# kelas netral paling sedikit, jadi datanya digandakan 3x (hanya data latih)
idx = np.arange(len(ytr))
net = np.where(np.array(ytr) == "neutral")[0]
idx = np.concatenate([idx, net, net])
clf.fit(A[idx], np.array(ytr)[idx])

os.makedirs("model", exist_ok=True)
onx = convert_sklearn(clf, initial_types=[("x", FloatTensorType([None, B.shape[1]]))],
                      options={id(clf): {"zipmap": False}})
open("model/float32.onnx", "wb").write(onx.SerializeToString())
quantize_dynamic("model/float32.onnx", "model/int8.onnx", weight_type=QuantType.QInt8)
joblib.dump(vec, "model/vectorizer.joblib")

hasil = {}
for nama in ("float32", "int8"):
    s = ort.InferenceSession(f"model/{nama}.onnx", providers=["CPUExecutionProvider"])
    pred = s.run(None, {"x": B})[0]
    t = time.perf_counter()
    for i in range(200):
        s.run(None, {"x": B[i:i+1]})
    hasil[nama] = {"akurasi": accuracy_score(yte, pred),
                   "latensi_ms": (time.perf_counter() - t) / 200 * 1000,
                   "ukuran_kb": os.path.getsize(f"model/{nama}.onnx") / 1024,
                   "confusion_matrix": confusion_matrix(yte, pred).tolist(),
                   "report": classification_report(yte, pred, output_dict=True)}
    print(nama, {k: hasil[nama][k] for k in ("akurasi", "latensi_ms", "ukuran_kb")})
    print(classification_report(yte, pred), confusion_matrix(yte, pred))
json.dump(hasil, open("model/evaluasi.json", "w"), indent=2)
