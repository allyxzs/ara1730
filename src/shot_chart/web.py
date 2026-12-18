"""Trilingual web page (EN default, PT/ES, localStorage)."""

PAGE = r'''
<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ara1730 · Basketball Shot Chart</title><style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;background:radial-gradient(900px 500px at 85% -10%,#4ade8033,transparent),linear-gradient(160deg,#070b14,#0d1424 55%,#0a0f1c);color:#e8eefc;min-height:100vh}
.wrap{max-width:1120px;margin:0 auto;padding:28px 18px 40px}
header{display:flex;flex-wrap:wrap;gap:14px;align-items:flex-start;justify-content:space-between}
h1{font-size:clamp(28px,5vw,46px);margin:0;line-height:1.05}h1 .num{color:#4ade80}
.sub{color:#a9b8d8;font-size:17px;margin:8px 0 0;max-width:640px}
.langs{display:flex;gap:6px;background:#ffffff14;border:1px solid #ffffff22;border-radius:999px;padding:5px}
.langs button{border:0;background:transparent;color:#c7d3ee;padding:7px 14px;border-radius:999px;cursor:pointer;font-weight:700}
.langs button.on{background:#4ade80;color:#10131c}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0}.chip{border:1px solid #4ade8066;color:#4ade80;border-radius:999px;padding:5px 12px;font-size:13px;font-weight:650;background:#ffffff0a}
.grid{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:18px}@media(max-width:820px){.grid{grid-template-columns:minmax(0,1fr)}}
.card{background:linear-gradient(165deg,#ffffff14,#ffffff08);border:1px solid #ffffff1f;border-radius:22px;padding:20px;backdrop-filter:blur(10px);box-shadow:0 18px 44px #0008;min-width:0}
.card h2{margin:0 0 14px;font-size:15px;letter-spacing:.14em;text-transform:uppercase;color:#9fb2d8}
.hero-cap{color:#4ade80;font-weight:700;margin:12px 2px 0}
.court{position:relative;height:230px;border-radius:18px;overflow:hidden;border:1px solid #ffffff2a}
.court.sand{background:linear-gradient(90deg,#3a2a16,#6b4a1e 48%,#2a1e10 52%,#5c3f1c),repeating-linear-gradient(0deg,#ffffff10 0 2px,transparent 2px 26px);background-blend-mode:overlay}
.court .net{position:absolute;left:50%;top:0;bottom:0;width:8px;transform:translateX(-50%);background:repeating-linear-gradient(0deg,#4ade80 0 3px,#ffffff55 3px 9px)}
.dot{position:absolute;width:22px;height:22px;border-radius:50%;background:#4ade80;box-shadow:0 0 0 5px #ffffff22,0 6px 16px #000a}
.dot.big{width:30px;height:30px}.d1{left:22%;top:30%}.d2{left:34%;top:64%}.d3{right:34%;top:34%}.d4{right:20%;top:62%}
.wind{position:absolute;top:14px;left:16px;color:#fff;font-weight:800;letter-spacing:.3em;text-shadow:0 2px 8px #000}
.sun{position:absolute;top:10px;right:16px;font-size:30px;color:#4ade80}
.court.wheel{background:radial-gradient(circle at 50% 50%,#4ade8026,#0c1426 62%)}
.zone{position:absolute;width:52px;height:52px;border-radius:50%;border:2px solid #4ade80;background:#101a30;color:#fff;font-size:19px;font-weight:800;cursor:pointer;transform:translate(-50%,-50%)}
.zone:hover,.zone.on{background:#4ade80;color:#10131c}
.z1{left:78%;top:72%}.z2{left:78%;top:28%}.z3{left:50%;top:16%}.z4{left:22%;top:28%}.z5{left:22%;top:72%}.z6{left:50%;top:84%}
.hub{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);font-size:42px;color:#4ade80}
.court-svg{width:100%;height:230px;background:linear-gradient(160deg,#3d2a12,#241708);border-radius:18px;border:1px solid #ffffff2a}
.court-svg rect,.court-svg circle,.court-svg path{fill:none;stroke:#f5e7c8;stroke-width:2.5}
.court-svg .rim{stroke:#4ade80;stroke-width:4}.court-svg .player{fill:#4ade80;stroke:#fff}
.court-svg .playpath{stroke:#4ade80;stroke-width:4;stroke-dasharray:9 7;stroke-linecap:round}
.court-svg .screen{stroke:#fff;stroke-width:5;stroke-linecap:round}
.court.heat{display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:1fr 1fr;gap:8px;padding:10px;background:#0c1426}
.cell{display:flex;align-items:center;justify-content:center;border-radius:14px;font-weight:750;color:#0d1322;text-align:center;padding:8px}
.h1{background:#facc15}.h2{background:#fb923c}.h3{background:#f87171}.h4{background:#38bdf8}.h5{background:#4ade80}.h6{background:#facc15}
.fields{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px}
.field{display:flex;flex-direction:column;gap:6px;font-size:13px;color:#b9c8e8;font-weight:650;min-width:0}
input,select{width:100%;min-width:0;background:#0b1222;color:#fff;border:1px solid #ffffff2e;border-radius:12px;padding:11px 12px;font-size:15px}
.actions{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}
.actions button{border:0;border-radius:999px;padding:12px 20px;font-weight:800;cursor:pointer;font-size:15px}
#run{background:#4ade80;color:#10131c}#demoBtn{background:#ffffff16;color:#e8eefc;border:1px solid #ffffff2e}
.big{font-size:clamp(30px,6vw,52px);font-weight:850;color:#4ade80;line-height:1;margin:4px 0 10px;word-break:break-word}
pre{background:#070d1a;border:1px solid #ffffff1c;border-radius:14px;padding:14px;overflow:auto;font-size:12.5px;line-height:1.55;max-height:420px;white-space:pre-wrap;word-break:break-word}
.note{color:#93a7cc;font-size:13.5px;line-height:1.55}footer{color:#7e92ba;font-size:13px;margin-top:20px;text-align:center}
</style></head><body><div class="wrap">
<header><div><h1><span class="num">ara1730</span> Basketball Shot Chart</h1><p class="sub" data-i18n="subtitle"></p></div>
<nav class="langs" aria-label="Language"><button type="button" data-lang="en">EN</button><button type="button" data-lang="pt">PT</button><button type="button" data-lang="es">ES</button></nav></header>
<div class="chips"><span class="chip">51 FGA charted</span><span class="chip">6 zones</span><span class="chip">eFG% by zone</span></div>
<div class="grid">
<section class="card"><div class="court heat"><span class="cell h1">corner 3</span><span class="cell h2">paint</span><span class="cell h3">rim</span><span class="cell h4">mid</span><span class="cell h5">arc 3</span><span class="cell h6">corner 3</span></div><p class="hero-cap" data-i18n="hero"></p>
<h2 style="margin-top:18px" data-i18n="inputs"></h2><div class="fields"><label class="field"><span data-i18n="f_rimMade">Rim made</span><input id="in-rimMade" name="rimMade" type="number" step="any" value="8"></label><label class="field"><span data-i18n="f_rimAtt">Rim attempts</span><input id="in-rimAtt" name="rimAtt" type="number" step="any" value="11"></label><label class="field"><span data-i18n="f_paintMade">Paint made</span><input id="in-paintMade" name="paintMade" type="number" step="any" value="5"></label><label class="field"><span data-i18n="f_paintAtt">Paint attempts</span><input id="in-paintAtt" name="paintAtt" type="number" step="any" value="9"></label><label class="field"><span data-i18n="f_midMade">Midrange made</span><input id="in-midMade" name="midMade" type="number" step="any" value="4"></label><label class="field"><span data-i18n="f_midAtt">Midrange attempts</span><input id="in-midAtt" name="midAtt" type="number" step="any" value="10"></label><label class="field"><span data-i18n="f_cornerMade">Corner 3 made</span><input id="in-cornerMade" name="cornerMade" type="number" step="any" value="3"></label><label class="field"><span data-i18n="f_cornerAtt">Corner 3 attempts</span><input id="in-cornerAtt" name="cornerAtt" type="number" step="any" value="5"></label><label class="field"><span data-i18n="f_arcMade">Arc 3 made</span><input id="in-arcMade" name="arcMade" type="number" step="any" value="6"></label><label class="field"><span data-i18n="f_arcAtt">Arc 3 attempts</span><input id="in-arcAtt" name="arcAtt" type="number" step="any" value="16"></label><label class="field"><span data-i18n="f_ftMade">Free throws made</span><input id="in-ftMade" name="ftMade" type="number" step="any" value="7"></label><label class="field"><span data-i18n="f_ftAtt">Free throw attempts</span><input id="in-ftAtt" name="ftAtt" type="number" step="any" value="9"></label></div>
<div class="actions"><button type="button" id="run" data-i18n="run"></button><button type="button" id="demoBtn" data-i18n="demo"></button></div>
<p class="note" data-i18n="note"></p></section>
<section class="card"><h2 data-i18n="result"></h2><div class="big" id="big">—</div><pre id="out">…</pre></section>
</div><footer data-i18n="footer"></footer></div>
<script>
const I18N = {"en": {"run": "Run analysis", "demo": "Load demo", "result": "Result", "inputs": "Your inputs", "loading": "Working…", "error": "Could not run: ", "footer": "Local and private · 127.0.0.1 only · no account, no cloud, no telemetry", "note": "Planning aid only — not medical or professional coaching advice. Warm up, respect pain and local rules, and check official sources for competition decisions.", "subtitle": "Every zone tells the truth about your shot diet.", "hero": "Court heat zones · eFG% · points per shot", "f_rimMade": "Rim made", "f_rimAtt": "Rim attempts", "f_paintMade": "Paint made", "f_paintAtt": "Paint attempts", "f_midMade": "Midrange made", "f_midAtt": "Midrange attempts", "f_cornerMade": "Corner 3 made", "f_cornerAtt": "Corner 3 attempts", "f_arcMade": "Arc 3 made", "f_arcAtt": "Arc 3 attempts", "f_ftMade": "Free throws made", "f_ftAtt": "Free throw attempts"}, "pt": {"run": "Executar análise", "demo": "Carregar demo", "result": "Resultado", "inputs": "Seus dados", "loading": "Processando…", "error": "Não foi possível executar: ", "footer": "Local e privado · só 127.0.0.1 · sem conta, sem nuvem, sem telemetria", "note": "Apenas apoio de planejamento — não é orientação médica nem de treinador profissional. Aqueça, respeite a dor e as regras locais e confira fontes oficiais para decisões de competição.", "subtitle": "Cada zona conta a verdade sobre sua dieta de arremessos.", "hero": "Zonas quentes da quadra · eFG% · pontos por arremesso", "f_rimMade": "Aro convertidos", "f_rimAtt": "Aro tentativas", "f_paintMade": "Garrafão convertidos", "f_paintAtt": "Garrafão tentativas", "f_midMade": "Média distância convertidos", "f_midAtt": "Média distância tentativas", "f_cornerMade": "Corner 3 convertidos", "f_cornerAtt": "Corner 3 tentativas", "f_arcMade": "Arco 3 convertidos", "f_arcAtt": "Arco 3 tentativas", "f_ftMade": "Lances livres convertidos", "f_ftAtt": "Lances livres tentativas"}, "es": {"run": "Ejecutar análisis", "demo": "Cargar demo", "result": "Resultado", "inputs": "Tus datos", "loading": "Procesando…", "error": "No se pudo ejecutar: ", "footer": "Local y privado · solo 127.0.0.1 · sin cuenta, sin nube, sin telemetría", "note": "Solo apoyo de planificación — no es consejo médico ni de entrenador profesional. Calienta, respeta el dolor y las reglas locales y consulta fuentes oficiales para decisiones de competición.", "subtitle": "Cada zona dice la verdad sobre tu dieta de tiros.", "hero": "Zonas calientes · eFG% · puntos por tiro", "f_rimMade": "Aro convertidos", "f_rimAtt": "Aro intentos", "f_paintMade": "Pintura convertidos", "f_paintAtt": "Pintura intentos", "f_midMade": "Media distancia convertidos", "f_midAtt": "Media distancia intentos", "f_cornerMade": "Esquina 3 convertidos", "f_cornerAtt": "Esquina 3 intentos", "f_arcMade": "Arco 3 convertidos", "f_arcAtt": "Arco 3 intentos", "f_ftMade": "Tiros libres convertidos", "f_ftAtt": "Tiros libres intentos"}};
const ENDPOINT = "/api/chart";
let lang = localStorage.getItem("ara1730-lang") || "en";
if (!I18N[lang]) lang = "en";
function applyLang(next) {
  lang = I18N[next] ? next : "en";
  localStorage.setItem("ara1730-lang", lang);
  document.documentElement.lang = lang === "pt" ? "pt-BR" : lang;
  document.querySelectorAll("[data-i18n]").forEach(function(el) {
    const v = I18N[lang][el.getAttribute("data-i18n")];
    if (v) el.textContent = v;
  });
  document.querySelectorAll("[data-lang]").forEach(function(b) {
    b.classList.toggle("on", b.getAttribute("data-lang") === lang);
  });
}
document.querySelectorAll("[data-lang]").forEach(function(b) {
  b.addEventListener("click", function() { applyLang(b.getAttribute("data-lang")); });
});
document.querySelectorAll("[data-rot]").forEach(function(b) {
  b.addEventListener("click", function() {
    const sel = document.getElementById("in-rotation");
    if (sel) sel.value = b.getAttribute("data-rot");
    document.querySelectorAll("[data-rot]").forEach(function(x) { x.classList.toggle("on", x === b); });
  });
});
function collect() {
  const data = {};
  document.querySelectorAll("[name]").forEach(function(el) {
    data[el.name] = el.type === "number" ? Number(el.value) : el.value;
  });
  return data;
}
function show(obj) {
  document.getElementById("out").textContent = JSON.stringify(obj, null, 2);
  let big = "—";
  Object.keys(obj).forEach(function(k) {
    if (big === "—" && typeof obj[k] === "number") big = k + ": " + obj[k];
  });
  document.getElementById("big").textContent = big;
}
async function call(path, opts) {
  document.getElementById("out").textContent = I18N[lang].loading;
  try {
    const r = await fetch(path, opts);
    const obj = await r.json();
    if (!r.ok) throw new Error(obj.error || r.status);
    show(obj);
  } catch (e) {
    document.getElementById("out").textContent = I18N[lang].error + e.message;
    document.getElementById("big").textContent = "—";
  }
}
document.getElementById("run").addEventListener("click", function() {
  call(ENDPOINT, {method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify(collect())});
});
document.getElementById("demoBtn").addEventListener("click", function() { call("/api/demo"); });
applyLang(lang);
call("/api/demo");
</script></body></html>
'''
