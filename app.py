from flask import Flask, request, jsonify
from engine import cek

app = Flask(__name__)
HALAMAN = """<!doctype html><html lang="id"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Cek Ulasan</title>
<style>
:root{color-scheme:light dark;--bg:#eef3f1;--fg:#14302b;--kotak:#fff;--aksen:#0f6b5c}
@media(prefers-color-scheme:dark){:root{--bg:#10201d;--fg:#e3efec;--kotak:#19302b;--aksen:#3fae98}}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.6 system-ui,sans-serif}
input{display:block;margin:.6rem 0}.r{padding:.6rem .8rem;margin:.4rem 0;background:var(--kotak);border-left:.4rem solid #8a8f98}
.Negatif{border-color:#c8463d}.Positif{border-color:#2f9e62}
main{max-width:34rem;margin:auto;padding:2.5rem 1.2rem}h1{margin:0;font-size:2rem}
textarea{box-sizing:border-box;width:100%;min-height:8rem;padding:1rem;border:2px solid var(--aksen);border-radius:6px;background:var(--kotak);color:inherit;font:inherit}
button{margin-top:.6rem;padding:.7rem 1.4rem;border:0;border-radius:6px;background:var(--aksen);color:#fff;font:600 1rem system-ui;cursor:pointer}
.b{display:grid;grid-template-columns:5rem 1fr 3.5rem;gap:.6rem;align-items:center}
.b i{display:block;height:.7rem;background:var(--aksen);transition:width .4s}
</style><main><h1>Cek Ulasan</h1><p>Satu baris dihitung satu ulasan. Bisa juga pilih file CSV atau TXT.</p>
<textarea id="t" aria-label="Ulasan" placeholder="barangnya bagus&#10;pengiriman lama sekali"></textarea>
<input type="file" id="f" accept=".csv,.txt" aria-label="File ulasan">
<button id="k">Cek ulasan</button> <button id="u" hidden>Unduh hasil</button>
<h2 id="l" aria-live="polite"></h2><div id="s"></div><div id="d"></div></main>
<script>
let data=[];
const bersih=()=>{l.textContent=s.innerHTML=d.innerHTML="";u.hidden=true};
t.oninput=bersih;
f.onchange=async()=>{if(f.files[0]){t.value=await f.files[0].text();bersih()}};
k.onclick=async()=>{bersih();
const teks=t.value.split("\\n").map(x=>x.trim().replace(/^"(.*)"$/,"$1")).filter(x=>x);
if(!teks.length){l.textContent="Isi ulasannya dulu.";return}
if(teks.length>500){l.textContent="Maksimal 500 ulasan sekali cek.";return}
try{const r=await fetch("/api/banyak",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({teks})});
if(!r.ok)throw 0;data=await r.json()}catch(e){l.textContent="Server tidak merespons. Pastikan app.py masih jalan.";return}
l.textContent=data.length+" ulasan diperiksa";
for(const n of ["Negatif","Netral","Positif","Tidak dikenali"]){const j=data.filter(x=>x.label==n).length;
if(j)s.insertAdjacentHTML("beforeend",`<div class="b"><span>${n}</span><span><i style="width:${j/data.length*100}%"></i></span><span>${j}</span></div>`)}
const urut={Negatif:0,Netral:1,"Tidak dikenali":2,Positif:3};
data.sort((a,b)=>urut[a.label]-urut[b.label]);
for(const x of data){const e=document.createElement("div");e.className="r "+x.label;
e.textContent=x.label+(x.skor[x.label]?" "+x.skor[x.label]+"%":"")+" : "+x.teks;d.append(e)}
u.hidden=false};
u.onclick=()=>{const q=v=>'"'+String(v).replace(/^[=+@-]/,"'$&").replace(/"/g,'""')+'"';
const a=document.createElement("a");
a.href=URL.createObjectURL(new Blob(["\\ufeffulasan,label\\n"+data.map(x=>q(x.teks)+","+q(x.label)).join("\\n")],{type:"text/csv"}));
a.download="hasil_ulasan.csv";a.click()};
</script></html>"""

@app.get("/")
def index():
    return HALAMAN

@app.post("/api/cek")
def api():
    return jsonify(cek(str((request.get_json(silent=True) or {}).get("teks", ""))))

@app.post("/api/banyak")
def banyak():
    daftar = (request.get_json(silent=True) or {}).get("teks", [])
    return jsonify([{"teks": str(t), **cek(str(t))} for t in daftar[:500]])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
