"""Build a self-contained HTML page for labelling the review sample.

Reads review_items.json (94 items sampled from test_data_v3.json) and writes
etiketleme.html next to it. The page works offline: labels are kept in the
browser's localStorage and exported as a JSON file.

Usage:
    python3 data/v3_review/build_review_html.py
"""

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
items = json.loads((HERE / "review_items.json").read_text(encoding="utf-8"))
# Safe to embed inside <script>: no "</" sequence can close the tag.
data = json.dumps(items, ensure_ascii=False).replace("</", "<\\/")

PAGE = r"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Veri seti okuma ve etiketleme (v3)</title>
<style>
  :root {
    --bg: #f7f7f5; --card: #ffffff; --ink: #1f2328; --muted: #656d76;
    --line: #d8dee4; --accent: #0969da;
    --ok: #1a7f37; --bad: #cf222e; --art: #9a6700;
    --ok-bg: #dafbe1; --bad-bg: #ffebe9; --art-bg: #fff8c5;
  }
  @media (prefers-color-scheme: dark) {
    :root {
      --bg: #0d1117; --card: #161b22; --ink: #e6edf3; --muted: #8d96a0;
      --line: #30363d; --accent: #4493f8;
      --ok: #3fb950; --bad: #f85149; --art: #d29922;
      --ok-bg: #12261e; --bad-bg: #2d1416; --art-bg: #2b2111;
    }
  }
  * { box-sizing: border-box; }
  body { margin: 0; background: var(--bg); color: var(--ink);
         font: 16px/1.55 system-ui, -apple-system, "Segoe UI", sans-serif; }
  header { position: sticky; top: 0; z-index: 2; background: var(--bg);
           border-bottom: 1px solid var(--line); padding: 12px 20px; }
  .bar { display: flex; gap: 12px; align-items: center; flex-wrap: wrap; }
  .title { font-weight: 600; margin-right: auto; }
  .progress { height: 6px; background: var(--line); border-radius: 3px; margin-top: 10px; overflow: hidden; }
  .progress > div { height: 100%; background: var(--accent); width: 0; transition: width .2s; }
  .stats { color: var(--muted); font-size: 14px; }
  main { max-width: 860px; margin: 0 auto; padding: 24px 20px 120px; }
  .card { background: var(--card); border: 1px solid var(--line); border-radius: 10px; padding: 22px 24px; }
  .meta { display: flex; gap: 8px; align-items: baseline; flex-wrap: wrap; margin-bottom: 14px; }
  .pos { color: var(--muted); font-size: 14px; }
  .id { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-weight: 600; }
  .chip { font-size: 13px; padding: 1px 8px; border-radius: 10px; border: 1px solid var(--line); color: var(--muted); }
  .help { color: var(--muted); font-size: 14px; margin: 0 0 16px; }
  .field { margin: 10px 0; }
  .field .k { font-size: 13px; color: var(--muted); text-transform: uppercase; letter-spacing: .03em; }
  .field .v { font-size: 18px; }
  .analogy { font-size: 20px; margin: 8px 0 4px; }
  .formula { font-family: ui-monospace, Menlo, monospace; color: var(--muted); font-size: 14px; }
  .query { font-size: 19px; font-weight: 600; margin: 4px 0 14px; }
  .doc { border-left: 3px solid var(--line); padding: 6px 12px; margin: 10px 0; }
  .doc.rel2 { border-color: var(--ok); }
  .doc.rel1 { border-color: var(--accent); }
  .doc.neg { border-color: var(--bad); }
  .doc .k { font-size: 13px; font-weight: 600; color: var(--muted); }
  .labels { display: flex; gap: 10px; margin: 22px 0 12px; flex-wrap: wrap; }
  .labels button { flex: 1; min-width: 140px; padding: 12px; font-size: 16px; border-radius: 8px;
                   border: 1px solid var(--line); background: var(--card); color: var(--ink); cursor: pointer; }
  .labels button kbd { font-size: 12px; color: var(--muted); margin-left: 6px; }
  .labels button.on.ok  { background: var(--ok-bg);  border-color: var(--ok);  color: var(--ok); }
  .labels button.on.bad { background: var(--bad-bg); border-color: var(--bad); color: var(--bad); }
  .labels button.on.art { background: var(--art-bg); border-color: var(--art); color: var(--art); }
  textarea { width: 100%; min-height: 70px; padding: 10px; font: inherit; border-radius: 8px;
             border: 1px solid var(--line); background: var(--card); color: var(--ink); }
  nav { display: flex; gap: 10px; margin-top: 16px; align-items: center; }
  nav button, header button, header select { padding: 8px 14px; border-radius: 8px; border: 1px solid var(--line);
                background: var(--card); color: var(--ink); cursor: pointer; font: inherit; font-size: 14px; }
  nav .spacer { flex: 1; }
  .primary { background: var(--accent) !important; color: #fff !important; border-color: var(--accent) !important; }
  .keys { color: var(--muted); font-size: 13px; margin-top: 18px; }
  .done { text-align: center; padding: 40px 10px; }
  button:focus-visible, textarea:focus-visible, select:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
</style>
</head>
<body>
<header>
  <div class="bar">
    <div class="title">Veri seti okuma ve etiketleme · v3</div>
    <select id="filter" aria-label="Görev filtresi">
      <option value="all">Tüm görevler</option>
      <option value="triplet">Triplet</option>
      <option value="robustness">Dilsel dayanıklılık</option>
      <option value="analogy">Analoji</option>
      <option value="retrieval">Bilgi erişimi</option>
    </select>
    <button id="nextOpen">İlk etiketsiz öğe</button>
    <button id="export" class="primary">Dışa aktar (JSON)</button>
  </div>
  <div class="progress"><div id="pbar"></div></div>
  <div class="stats" id="stats"></div>
</header>
<main>
  <div class="card" id="card"></div>
  <nav>
    <button id="prev">← Önceki</button>
    <span class="spacer"></span>
    <button id="next">Sonraki →</button>
  </nav>
  <div class="keys">Kısayollar: <b>1</b> Doğru · <b>2</b> Yanlış · <b>3</b> Yapay · <b>←</b> / <b>→</b> önceki / sonraki · <b>N</b> nota git · nottan çıkmak için <b>Esc</b>. Etiketler tarayıcıda otomatik kaydedilir.</div>
</main>
<script>
const ITEMS = __DATA__;
const KEY = "semeval_v3_review_labels";
const HELP = {
  triplet: "\"Aynı anlam\" çapayla gerçekten aynı anlamda mı (bilgi eklemiyor, eksiltmiyor, yönü değiştirmiyor mu)? \"Farklı anlam\" tartışmasız farklı mı? Cümleler doğal mı?",
  robustness: {
    "Morfoloji": "Ek değişikliği cümlenin anlamını korumalı.",
    "Yazım hatası": "İkinci cümle, birincinin gerçek bir kullanıcının yapabileceği türden hatalı yazımı olmalı.",
    "Olumsuzluk": "İkinci cümle birincinin anlamını tersine çevirmeli ya da onunla çelişmeli."
  },
  analogy: "İlişki doğru mu, yönü doğru mu, cevap tek ve tartışmasız mı, kelimeler yaygın mı?",
  retrieval: "[2] soruyu tam cevaplamalı, [1] kısmen ilgili olmalı, çeldirici soruyu CEVAPLAMAMALI. Sorgu gerçek bir kullanıcının yazacağı gibi mi, metinler doğal mı?"
};
const LABELS = [["ok", "Doğru", "1"], ["bad", "Yanlış", "2"], ["art", "Yapay", "3"]];

let store = {};
try { store = JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) { store = {}; }
const keyOf = it => it.task + ":" + it.id;
const save = () => localStorage.setItem(KEY, JSON.stringify(store));
let view = ITEMS.map((_, i) => i);
let pos = 0;

function esc(s) {
  return String(s).replace(/[&<>"']/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"}[c]));
}
function entry(it) { return store[keyOf(it)] || {labels: [], note: ""}; }
function labelled(it) { return entry(it).labels.length > 0; }

function render() {
  const card = document.getElementById("card");
  if (!view.length) { card.innerHTML = "<p>Bu filtrede öğe yok.</p>"; return; }
  const it = ITEMS[view[pos]];
  const e = entry(it);
  let body = "";
  const help = it.task === "robustness" ? HELP.robustness[it.sub] : HELP[it.task];
  if (it.task === "triplet" || it.task === "robustness") {
    body = it.fields.map(([k, v]) => `<div class="field"><div class="k">${esc(k)}</div><div class="v">${esc(v)}</div></div>`).join("");
  } else if (it.task === "analogy") {
    body = `<div class="analogy"><b>${esc(it.a)}</b>, <b>${esc(it.b)}</b> için neyse; <b>${esc(it.d)}</b> de <b>${esc(it.c)}</b> için odur.</div>
            <div class="formula">${esc(it.a)} − ${esc(it.b)} + ${esc(it.c)} = ${esc(it.d)}</div>`;
  } else {
    body = `<div class="field"><div class="k">Sorgu</div></div><div class="query">${esc(it.query)}</div>` +
      it.docs.map(([k, v, cls]) => `<div class="doc ${cls}"><div class="k">${esc(k)}</div><div>${esc(v)}</div></div>`).join("");
  }
  const taskName = {triplet: "Triplet", robustness: "Dilsel dayanıklılık", analogy: "Analoji", retrieval: "Bilgi erişimi"}[it.task];
  card.innerHTML = `
    <div class="meta">
      <span class="pos">${pos + 1} / ${view.length}</span>
      <span class="id">${esc(it.id)}</span>
      <span class="chip">${esc(taskName)}</span>
      <span class="chip">${esc(it.tag)}</span>
    </div>
    <p class="help">${esc(help)}</p>
    ${body}
    <div class="labels" role="group" aria-label="Etiket">
      ${LABELS.map(([cls, txt, k]) => `<button data-l="${cls}" class="${cls} ${e.labels.includes(cls) ? "on" : ""}" aria-pressed="${e.labels.includes(cls)}">${txt}<kbd>${k}</kbd></button>`).join("")}
    </div>
    <textarea id="note" placeholder="Not (isteğe bağlı): ne yanlış, ne yapay, nasıl olmalı?">${esc(e.note)}</textarea>`;
  card.querySelectorAll(".labels button").forEach(b => b.onclick = () => toggle(b.dataset.l));
  document.getElementById("note").oninput = ev => { const x = entry(it); x.note = ev.target.value; store[keyOf(it)] = x; save(); stats(); };
  stats();
}

function toggle(l) {
  const it = ITEMS[view[pos]];
  const e = entry(it);
  if (l === "ok") {
    e.labels = e.labels.includes("ok") ? [] : ["ok"];
  } else {
    e.labels = e.labels.filter(x => x !== "ok");
    e.labels = e.labels.includes(l) ? e.labels.filter(x => x !== l) : [...e.labels, l];
  }
  store[keyOf(it)] = e; save(); render();
}

function stats() {
  const done = ITEMS.filter(labelled).length;
  const count = l => ITEMS.filter(it => entry(it).labels.includes(l)).length;
  document.getElementById("pbar").style.width = (100 * done / ITEMS.length) + "%";
  document.getElementById("stats").textContent =
    `${done} / ${ITEMS.length} öğe etiketlendi · Doğru ${count("ok")} · Yanlış ${count("bad")} · Yapay ${count("art")}`;
}

function go(d) { if (!view.length) return; pos = Math.max(0, Math.min(view.length - 1, pos + d)); render(); window.scrollTo(0, 0); }

document.getElementById("prev").onclick = () => go(-1);
document.getElementById("next").onclick = () => go(1);
document.getElementById("filter").onchange = ev => {
  const f = ev.target.value;
  view = ITEMS.map((_, i) => i).filter(i => f === "all" || ITEMS[i].task === f);
  pos = 0; render();
};
document.getElementById("nextOpen").onclick = () => {
  const i = view.findIndex(ix => !labelled(ITEMS[ix]));
  if (i >= 0) { pos = i; render(); window.scrollTo(0, 0); }
  else { document.getElementById("stats").textContent += " · Bu filtrede etiketsiz öğe kalmadı."; }
};
document.getElementById("export").onclick = () => {
  const out = {
    source: "data/test_data_v3.json (sürüm 3.0)",
    exported_at: new Date().toISOString(),
    total: ITEMS.length,
    labelled: ITEMS.filter(labelled).length,
    items: ITEMS.map(it => ({task: it.task, id: it.id, tag: it.tag, labels: entry(it).labels, note: entry(it).note}))
  };
  const blob = new Blob([JSON.stringify(out, null, 2)], {type: "application/json"});
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = "okuma_etiketleri.json";
  a.click();
  URL.revokeObjectURL(a.href);
};
document.addEventListener("keydown", ev => {
  if (ev.target.tagName === "TEXTAREA") { if (ev.key === "Escape") ev.target.blur(); return; }
  if (ev.target.tagName === "SELECT") return;
  if (ev.key === "1") toggle("ok");
  else if (ev.key === "2") toggle("bad");
  else if (ev.key === "3") toggle("art");
  else if (ev.key === "ArrowRight") go(1);
  else if (ev.key === "ArrowLeft") go(-1);
  else if (ev.key.toLowerCase() === "n") { ev.preventDefault(); document.getElementById("note").focus(); }
});
render();
</script>
</body>
</html>
"""

out = HERE / "etiketleme.html"
out.write_text(PAGE.replace("__DATA__", data), encoding="utf-8")
print(f"Wrote {out} ({len(items)} items)")
