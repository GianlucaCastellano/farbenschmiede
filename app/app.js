const API = "http://localhost:8000";
const $ = (id) => document.getElementById(id);

let toastTimer;
let searchTimer;

async function api(path, options = {}) {
  const res = await fetch(`${API}${path}`, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  const data = await res.json().catch(() => null);
  if (!res.ok) throw new Error(data?.detail || `Fehler (${res.status})`);
  return data;
}

function toast(msg) {
  $("toast").textContent = msg;
  $("toast").hidden = false;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => ($("toast").hidden = true), 2500);
}

function renderColors(colors) {
  const entries = Object.entries(colors || {});
  const grid = $("grid");
  grid.innerHTML = "";
  $("count").textContent = `${entries.length} Farben`;
  $("empty").hidden = entries.length > 0;

  for (const [code, data] of entries) {
    const card = document.createElement("button");
    card.type = "button";
    card.className = "card";
    card.onclick = () => openDetail(code);

    const swatch = document.createElement("div");
    swatch.className = "swatch";
    swatch.style.backgroundColor = data.hex;

    const info = document.createElement("div");
    info.className = "card-info";

    const name = document.createElement("div");
    name.className = "card-name";
    name.textContent = data.name;

    const meta = document.createElement("div");
    meta.className = "card-meta";
    meta.innerHTML = "<span></span><span class='mono'></span>";
    meta.children[0].textContent = code;
    meta.children[1].textContent = data.hex;

    info.append(name, meta);
    card.append(swatch, info);
    grid.appendChild(card);
  }
}

async function loadColors() {
  const q = $("search").value.trim();
  const path = q ? `/colors/search?q=${encodeURIComponent(q)}` : "/colors";
  try {
    const data = await api(path);
    renderColors(data.colors);
  } catch (err) {
    $("count").textContent = "Offline";
    toast(err.message);
  }
}

async function openDetail(code) {
  try {
    const c = await api(`/colors/${encodeURIComponent(code)}`);
    $("detail-swatch").style.backgroundColor = c.hex;
    $("detail-code").textContent = c.code;
    $("detail-name").textContent = c.name;
    $("detail-hex").textContent = c.hex;
    $("detail-dialog").showModal();
  } catch (err) {
    toast(err.message);
  }
}

$("search").addEventListener("input", () => {
  clearTimeout(searchTimer);
  searchTimer = setTimeout(loadColors, 150);
});

$("open-add").onclick = () => {
  $("add-error").hidden = true;
  $("add-form").reset();
  $("add-picker").value = "#D6C794";
  $("add-hex").value = "#D6C794";
  $("add-dialog").showModal();
};

$("cancel-add").onclick = () => $("add-dialog").close();
$("close-detail").onclick = () => $("detail-dialog").close();

$("add-picker").oninput = () => ($("add-hex").value = $("add-picker").value.toUpperCase());
$("add-hex").oninput = () => {
  const hex = $("add-hex").value.trim().replace(/^#/, "");
  if (/^[0-9a-fA-F]{6}$/.test(hex)) $("add-picker").value = `#${hex}`;
};

$("add-form").onsubmit = async (e) => {
  e.preventDefault();
  $("add-error").hidden = true;
  try {
    const created = await api("/colors", {
      method: "POST",
      body: JSON.stringify({
        code: $("add-code").value.trim(),
        name: $("add-name").value.trim(),
        hex: $("add-hex").value.trim(),
      }),
    });
    $("add-dialog").close();
    toast(`${created.code} gespeichert`);
    loadColors();
  } catch (err) {
    $("add-error").textContent = err.message;
    $("add-error").hidden = false;
  }
};

$("copy-hex").onclick = async () => {
  const hex = $("detail-hex").textContent;
  await navigator.clipboard.writeText(hex);
  toast(`${hex} kopiert`);
};

for (const d of [$("add-dialog"), $("detail-dialog")]) {
  d.addEventListener("click", (e) => e.target === d && d.close());
}

loadColors();
