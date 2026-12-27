from flask import Flask, request, jsonify
import json, os
from engine import cek

app = Flask(__name__)
HALAMAN = r"""<!doctype html><html lang="id"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Cek Ulasan</title>
<style>
:root{--h:#10362f;--a:#0f766e;--bg:#f3f7f5;--k:#fff;--neg:#d1495b;--net:#e09f3e;--pos:#2a9d6f}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--h);font:16px/1.6 "Segoe UI",system-ui,sans-serif}
.w{max-width:62rem;margin:auto;padding:0 1.2rem}header{background:linear-gradient(135deg,#0b3b36,#0f766e 60%,#2a9d6f);color:#fff;padding:3.5rem 0}
.g{display:grid;grid-template-columns:repeat(auto-fit,minmax(17rem,1fr));gap:2rem;align-items:center}
h1{font-size:clamp(2.2rem,6vw,3.6rem);line-height:1.1;margin:.3rem 0 1rem}h2{margin:0 0 .6rem}
.mulai{display:inline-block;background:#ffd166;color:#10362f;font-weight:700;padding:.8rem 1.6rem;border-radius:2rem;text-decoration:none}
.q{background:#fff;color:var(--h);border-radius:1rem;padding:1rem 1.2rem;margin:.7rem 0;box-shadow:0 10px 30px #0003}.q b{float:right;font-size:.85rem}
section.k{background:var(--k);border-radius:1rem;padding:1.5rem;margin:1.5rem auto;box-shadow:0 4px 18px #10362f14}
textarea{width:100%;min-height:9rem;padding:1rem;border:2px solid #cfe0da;border-radius:.8rem;font:inherit}textarea:focus{outline:3px solid var(--a)}
button{font:600 .95rem inherit;border:2px solid var(--a);border-radius:2rem;padding:.55rem 1.2rem;background:#fff;color:var(--a);cursor:pointer;margin:.3rem .3rem .3rem 0}
button.u{background:var(--a);color:#fff}[hidden]{display:none!important}
.n{display:grid;grid-template-columns:repeat(3,1fr);gap:.8rem}.n div{border-radius:.8rem;color:#fff;text-align:center;padding:.8rem}.n strong{display:block;font-size:2rem}
.bar{display:flex;height:1rem;border-radius:1rem;overflow:hidden;margin:1rem 0}
.r{border-left:.45rem solid #999;background:#f8faf9;border-radius:.6rem;padding:.8rem 1rem;margin:.6rem 0;overflow-wrap:anywhere}.r small{display:block;font-weight:700}
nav{position:sticky;top:0;z-index:2;background:#0b3b36}nav .w{display:flex;gap:1.4rem;flex-wrap:wrap;padding-top:.6rem;padding-bottom:.6rem}nav a{color:#fff;text-decoration:none;font-weight:600}
section{scroll-margin-top:3.5rem}.tb{overflow-x:auto}table{width:100%;border-collapse:collapse;margin:.4rem 0 1.2rem}th,td{border:1px solid #d5e3de;padding:.4rem .7rem;text-align:center}th{background:#e4f0ec}
.Negatif{--c:var(--neg)}.Netral{--c:var(--net)}.Positif{--c:var(--pos)}.r{border-color:var(--c,#999)}.r small{color:var(--c,#666)}.n div,.bar i{background:var(--c)}
/* polesan */
nav{background:#0b3b36ee;backdrop-filter:blur(8px)}nav a{padding:.25rem .8rem;border-radius:2rem;transition:.2s}nav a:hover{background:#ffffff26}
header{padding:4.5rem 0 3rem;background:radial-gradient(circle at 85% 15%,#ffd16640,transparent 35%),linear-gradient(135deg,#0b3b36,#0f766e 60%,#2a9d6f)}
#analisis{position:relative}section.k{border:1px solid #dcebe6;box-shadow:0 12px 32px #10362f12;padding:1.8rem}h2{font-size:1.45rem}
textarea{background:#f8fbfa;transition:.2s}textarea:focus{background:#fff;border-color:var(--a);outline:4px solid #0f766e33}
input[type=file]{margin-left:.5rem;padding:.5rem;border:1px dashed #9dc4b9;border-radius:.6rem;max-width:100%}
button{transition:.2s}button:hover{transform:translateY(-2px);box-shadow:0 6px 14px #0f766e33}button:disabled{opacity:.6;cursor:wait}
.q{animation:naik .6s both}.q:nth-child(2){animation-delay:.15s;margin-left:1.5rem}.q:nth-child(3){animation-delay:.3s}.q b{color:var(--c)}
.n div{box-shadow:0 8px 18px #0002}.r{animation:naik .35s both}.saring button.aktif{background:var(--a);color:#fff}
details{border:1px solid #dcebe6;border-radius:.7rem;padding:.6rem 1rem;margin:.5rem 0}summary{cursor:pointer;font-weight:600}
tbody tr:nth-child(even){background:#f6faf9}footer{text-align:center;padding:1.5rem;color:#5b7a73;font-size:.9rem}
@keyframes naik{from{opacity:0;transform:translateY(10px)}}@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}html{scroll-behavior:auto}}
/* aurora */
body{background:#06141c}header{background:transparent}main,footer{position:relative}footer{color:#a9d8cd}
.au{position:fixed;inset:0;z-index:-1;pointer-events:none;overflow:hidden}.au i{position:absolute;width:60vmax;height:60vmax;border-radius:50%;filter:blur(70px);opacity:.55;animation:au 14s ease-in-out infinite alternate}
.au i:nth-child(1){background:#14b8a6;top:-25vmax;left:-15vmax}.au i:nth-child(2){background:#7c3aed;top:-10vmax;right:-25vmax;animation-delay:-5s}.au i:nth-child(3){background:#22c55e;bottom:-35vmax;left:20vw;animation-delay:-9s}
@keyframes au{to{transform:translate(12vw,10vh) scale(1.25)}}
section.k{background:#fffffff2}
.mq{overflow:hidden;color:#d5fff3;border-block:1px solid #ffffff26;padding:.6rem 0;white-space:nowrap}.mq div{display:inline-block;animation:mq 22s linear infinite}.mq span{margin-right:3rem}@keyframes mq{to{transform:translateX(-50%)}}
#intro{position:fixed;inset:0;z-index:20;background:#06141ce6;display:grid;place-content:center;justify-items:center;color:#fff;transition:opacity .6s;perspective:900px}
#intro.selesai{opacity:0;pointer-events:none}.denah{display:grid;grid-template-columns:repeat(2,8.5rem);gap:.6rem;transform-style:preserve-3d;transform:rotateX(55deg) rotateZ(-45deg);margin:3rem 0;animation:putar 3.5s ease-out both}
.denah b{height:8.5rem;display:grid;place-content:center;text-align:center;border:2px solid #5eead4;background:#0f766e66;box-shadow:-8px 8px 0 #0b3b36;animation:bangun .8s both}
.denah b:nth-child(2){animation-delay:.4s}.denah b:nth-child(4){animation-delay:.8s}.denah b:nth-child(3){animation-delay:1.2s}
@keyframes bangun{from{opacity:0;transform:translateZ(140px)}}@keyframes putar{from{transform:rotateX(0) rotateZ(0) scale(.8)}}
#cara{height:320vh;position:relative}.pin{position:sticky;top:0;height:100vh;overflow:hidden;display:flex;flex-direction:column;justify-content:center;color:#fff}
.pin h2{padding:0 8vw;font-size:2rem}.rel{display:flex;gap:4vw;padding:0 8vw;width:max-content;will-change:transform}
.rel article{width:min(75vw,26rem);min-height:15rem;padding:2rem;border-radius:1.5rem;background:#ffffff1a;border:1px solid #ffffff40;backdrop-filter:blur(12px)}.rel em{font-size:3rem;color:#5eead4;font-style:normal;font-weight:700}
@media(prefers-reduced-motion:reduce){#intro{display:none}#cara{height:auto}.pin{position:static;height:auto}.rel{flex-wrap:wrap;width:auto}}
</style>
<div class="au" aria-hidden="true"><i></i><i></i><i></i></div>
<div id="intro"><h2>Alur Cek Ulasan</h2><div class="denah"><b>1<br>Ulasan</b><b>2<br>TF-IDF</b><b>4<br>Hasil</b><b>3<br>ANN ONNX</b></div><button id="lewati">Lewati</button></div>
<nav><div class="w"><a href="#analisis">Analisis</a><a href="#riwayat">Riwayat</a><a href="#evaluasi">Evaluasi Model</a><a href="#cara">Cara Kerja</a></div></nav>
<header><div class="w g"><div><div>Intelligent Business Process &amp; Predictive Analytics: Analisis Sentimen Ulasan Produk</div><h1>Cek Ulasan</h1>
<p>Kenali keluhan pembeli lebih cepat. Ulasan dikelompokkan menjadi positif, netral, atau negatif oleh model AI.</p>
<a class="mulai" href="#analisis">Mulai Analisis</a></div>
<div aria-label="Contoh hasil"><div class="q Positif">Barangnya sesuai, pengiriman cepat <b>Positif</b></div>
<div class="q Netral">Paket sampai hari Selasa <b>Netral</b></div><div class="q Negatif">Sudah rusak waktu dibuka <b>Negatif</b></div></div></div></header>
<div class="mq" aria-hidden="true"><div id="mq"><span>● Barangnya sesuai pesanan</span><span>● Pengiriman lama sekali</span><span>● Paket sampai hari Selasa</span><span>● Pelayanannya ramah</span></div></div>
<main class="w"><section class="k" id="analisis"><h2>Periksa ulasan</h2><p>Satu baris dihitung satu ulasan, maksimal 500.</p>
<textarea id="t" aria-label="Ulasan" placeholder="Ketik atau tempel ulasan di sini"></textarea>
<p id="hitung">0 ulasan</p><p><label>Atau pilih file CSV/TXT: <input type="file" id="f" accept=".csv,.txt"></label></p>
<button class="u" id="k">Cek ulasan</button><button id="c">Isi contoh</button><button id="x">Bersihkan</button><p id="l" role="status"></p></section>
<section class="k" id="h" hidden><h2>Ringkasan</h2><div class="n" id="n"></div><div class="bar" id="b"></div>
<button id="u">Unduh hasil CSV</button><p class="saring" id="sr"><button class="aktif">Semua</button><button>Negatif</button><button>Netral</button><button>Positif</button></p><div id="d"></div></section>
<section class="k" id="riwayat"><h2>Riwayat</h2><p>Tersimpan di browser ini, 20 pengecekan terakhir.</p><button id="hr">Hapus riwayat</button><div id="rw"></div></section>
<section class="k" id="evaluasi"><h2>Evaluasi Model</h2><p>Diukur pada 500 data uji.</p>__EVALUASI__</section>
</main>
<section id="cara"><div class="pin"><h2>Cara kerja</h2><div class="rel" id="rel"><article><em>01</em><h3>Masukkan ulasan</h3><p>Ketik, tempel, atau pilih file CSV/TXT. Satu baris satu ulasan.</p></article><article><em>02</em><h3>Ubah jadi angka</h3><p>TF-IDF memberi bobot pada kata dan pasangan kata.</p></article><article><em>03</em><h3>Dibaca model</h3><p>Jaringan saraf tiruan 64 neuron, format ONNX, dikuantisasi Int8.</p></article><article><em>04</em><h3>Lihat hasil</h3><p>Positif, netral, atau negatif. Model masih bisa keliru pada sindiran dan kalimat netral.</p></article></div></div></section>
<footer>Cek Ulasan · Tugas Besar Kecerdasan Buatan TIN7127 · Universitas Muhammadiyah Tangerang</footer>
<script>
let data=[];
const jumlah=()=>hitung.textContent=t.value.split("\n").filter(v=>v.trim()).length+" ulasan";
const saring=n=>{for(const b of sr.children)b.classList.toggle("aktif",b.textContent==n);for(const e of d.children)e.hidden=n!="Semua"&&!e.classList.contains(n)};
sr.onclick=e=>{if(e.target.tagName=="BUTTON")saring(e.target.textContent)};
const bersih=()=>{h.hidden=true;l.textContent="";jumlah()};
t.oninput=bersih;
x.onclick=()=>{t.value="";f.value="";bersih()};
c.onclick=()=>{t.value="pelayanannya ramah dan makanannya enak sekali\npengiriman lama, barang rusak, kecewa\ntoko buka jam delapan\ntidak enak sama sekali\nmantap, gak nyesel beli di sini";bersih()};
f.onchange=async()=>{if(f.files[0]){t.value=await f.files[0].text();bersih()}};
k.onclick=async()=>{bersih();
const teks=t.value.split("\n").map(v=>v.trim().replace(/^"(.*)"$/,"$1")).filter(v=>v);
if(!teks.length){l.textContent="Isi ulasannya dulu.";return}
if(teks.length>500){l.textContent="Maksimal 500 ulasan sekali cek.";return}
k.disabled=true;l.textContent="Sedang memeriksa...";
try{const r=await fetch("/api/banyak",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({teks})});
if(!r.ok)throw 0;data=await r.json();k.disabled=false}catch(e){k.disabled=false;l.textContent="Server tidak merespons. Pastikan app.py masih jalan.";return}
n.innerHTML=b.innerHTML=d.innerHTML="";
for(const s of ["Negatif","Netral","Positif"]){const j=data.filter(v=>v.label==s).length;
n.insertAdjacentHTML("beforeend",`<div class="${s}"><strong>${j}</strong>${s}</div>`);
b.insertAdjacentHTML("beforeend",`<i class="${s}" style="width:${j/data.length*100}%"></i>`)}
const urut={Negatif:0,Netral:1,"Tidak dikenali":2,Positif:3};
data.sort((p,q)=>urut[p.label]-urut[q.label]);
for(const v of data){const e=document.createElement("div"),m=document.createElement("small");e.className="r "+v.label;
m.textContent=v.label+(v.skor[v.label]?" · keyakinan "+v.skor[v.label]+"%":"");e.append(m,v.teks);d.append(e)}
riwayat.unshift({waktu:new Date().toLocaleString("id-ID"),hasil:data});riwayat=riwayat.slice(0,20);simpan();tampil();
saring("Semua");l.textContent=data.length+" ulasan diperiksa.";h.hidden=false;h.scrollIntoView()};
const ambil=()=>{try{return JSON.parse(localStorage.getItem("riwayat"))||[]}catch(e){return []}};
let riwayat=ambil();
const simpan=()=>{try{localStorage.setItem("riwayat",JSON.stringify(riwayat))}catch(e){}};
const tampil=()=>{rw.innerHTML="";hr.hidden=!riwayat.length;
if(!riwayat.length){rw.textContent="Belum ada riwayat.";return}
for(const q of riwayat){const o=document.createElement("details"),j=document.createElement("summary");
j.textContent=q.waktu+" · "+q.hasil.length+" ulasan · "+q.hasil.filter(v=>v.label=="Negatif").length+" negatif";o.append(j);
for(const v of q.hasil){const e=document.createElement("div");e.className="r "+v.label;e.textContent=v.label+" : "+v.teks;o.append(e)}rw.append(o)}};
hr.onclick=()=>{riwayat=[];simpan();tampil()};
tampil();
u.onclick=()=>{const q=v=>'"'+String(v).replace(/^[=+@-]/,"'$&").replace(/"/g,'""')+'"';
const a=document.createElement("a");
a.href=URL.createObjectURL(new Blob(["\ufeffulasan,label\n"+data.map(v=>q(v.teks)+","+q(v.label)).join("\n")],{type:"text/csv"}));
a.download="hasil_ulasan.csv";a.click()};
const tutup=()=>{intro.classList.add("selesai")};
lewati.onclick=tutup;
let sudah=false;try{sudah=sessionStorage.getItem("intro");sessionStorage.setItem("intro","1")}catch(e){}
if(sudah)intro.remove();else setTimeout(tutup,3800);
document.getElementById("mq").innerHTML+=document.getElementById("mq").innerHTML;
const diam=matchMedia("(prefers-reduced-motion: reduce)").matches,kartuAtas=document.querySelector("header .g").children;
const gulir=()=>{if(diam)return;
kartuAtas[0].style.transform=`translateY(${Math.min(scrollY,600)*.25}px)`;kartuAtas[1].style.transform=`translateY(${Math.min(scrollY,600)*-.12}px)`;
const p=Math.min(1,Math.max(0,-cara.getBoundingClientRect().top/(cara.offsetHeight-innerHeight)));
rel.style.transform=`translateX(${-p*Math.max(0,rel.scrollWidth-innerWidth)}px)`};
addEventListener("scroll",gulir,{passive:true});addEventListener("resize",gulir);gulir();
</script></html>"""

def tabel(judul, baris):
    isi = "".join("<tr>" + "".join(f"<{t}>{c}</{t}>" for c in b) + "</tr>"
                  for i, b in enumerate(baris) for t in ["th" if i == 0 else "td"])
    return f'<h3>{judul}</h3><div class="tb"><table>{isi}</table></div>'

def evaluasi():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "model", "evaluasi.json")
    with open(path) as f:
        e = json.load(f)
    f32, i8 = e["float32"], e["int8"]
    nama = {"negative": "Negatif", "neutral": "Netral", "positive": "Positif"}
    pct = lambda v: f"{v * 100:.1f}%"
    return (
        tabel("Float32 dan Int8", [["Metrik", "Float32", "Int8"],
            ["Akurasi", pct(f32["akurasi"]), pct(i8["akurasi"])],
            ["F1 makro"] + [f'{m["report"]["macro avg"]["f1-score"]:.2f}' for m in (f32, i8)],
            ["Ukuran (KB)"] + [f'{m["ukuran_kb"]:.0f}' for m in (f32, i8)],
            ["Latensi model (ms)"] + [f'{m["latensi_ms"]:.3f}' for m in (f32, i8)]])
        + tabel("Tiap kelas (Int8)", [["Kelas", "Precision", "Recall", "F1-score"]] + [
            [v] + [pct(i8["report"][k][x]) for x in ("precision", "recall", "f1-score")]
            for k, v in nama.items()])
        + tabel("Confusion matrix (baris: asli, kolom: prediksi)", [["", *nama.values()]] + [
            [f"<b>{v}</b>", *i8["confusion_matrix"][n]] for n, v in enumerate(nama.values())])
        + tabel("Pengujian sistem (hasil uji.py di komputer pengembang)", [["Pengujian", "Hasil"],
            ["Konsistensi web dan terminal", "50 dari 50"],
            ["Latensi API lokal", "1,06 ms"], ["RAM puncak", "176 MB"]]))

@app.get("/")
def index():
    return HALAMAN.replace("__EVALUASI__", evaluasi())

@app.post("/api/cek")
def api():
    return jsonify(cek(str((request.get_json(silent=True) or {}).get("teks", ""))))

@app.post("/api/banyak")
def banyak():
    daftar = (request.get_json(silent=True) or {}).get("teks", [])
    return jsonify([{"teks": str(t), **cek(str(t))} for t in daftar[:500]])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
