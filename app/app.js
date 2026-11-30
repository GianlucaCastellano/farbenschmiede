const API_BASE = "http://localhost:8000";

const els = {
  searchInput: document.getElementById("search-input"),
  resultCount: document.getElementById("result-count"),
  colorGrid: document.getElementById("color-grid"),
  emptyState: document.getElementById("empty-state"),
  openAddBtn: document.getElementById("open-add-btn"),
  addDialog: document.getElementById("add-dialog"),
  closeAddBtn: document.getElementById("close-add-btn"),
  cancelAddBtn: document.getElementById("cancel-add-btn"),
  addForm: document.getElementById("add-form"),
  addCode: document.getElementById("add-code"),
  addName: document.getElementById("add-name"),
  addPicker: document.getElementById("add-picker"),
  addHex: document.getElementById("add-hex"),
  addError: document.getElementById("add-error"),
  detailDialog: document.getElementById("detail-dialog"),
  closeDetailBtn: document.getElementById("close-detail-btn"),
  detailSwatch: document.getElementById("detail-swatch"),
  detailCode: document.getElementById("detail-code"),
  detailName: document.getElementById("detail-name"),
  detailHex: document.getElementById("detail-hex"),
  copyHexBtn: document.getElementById("copy-hex-btn"),
  snackbar: document.getElementById("snackbar"),
};

let snackbarTimer = null;
let searchTimer = null;

async function apiRequest(path, options = {}) {
  const response = await fetch(`${API_BASE}${path}`, {
    headers: { "Content-Type": "application/json", ...options.headers },
    ...options,
  });

  const data = await response.json().catch(() => null);
  if (!response.ok) {
    throw new Error(data?.detail || `Fehler (${response.status})`);
  }
  return data;
}

function showSnackbar(message) {
  els.snackbar.textContent = message;
  els.snackbar.hidden = false;
  clearTimeout(snackbarTimer);
  snackbarTimer = setTimeout(() => {
    els.snackbar.hidden = true;
  }, 2500);
}

function renderColors(colorsObj) {
  const entries = Object.entries(colorsObj || {});
  els.colorGrid.innerHTML = "";
  els.resultCount.textContent = entries.length === 1 ? "1 Farbe" : `${entries.length} Farben`;

  if (entries.length === 0) {
    els.emptyState.hidden = false;
    return;
  }

  els.emptyState.hidden = true;
  const fragment = document.createDocumentFragment();

  for (const [code, data] of entries) {
    const card = document.createElement("button");
    card.type = "button";
    card.className = "color-card";
    card.addEventListener("click", () => loadSingleColor(code));

    const swatch = document.createElement("div");
    swatch.className = "color-swatch";
    swatch.style.backgroundColor = data.hex || "#ffffff";

    const info = document.createElement("div");
    info.className = "color-info";

    const nameEl = document.createElement("div");
    nameEl.className = "color-name";
    nameEl.textContent = data.name || "";

    const metaEl = document.createElement("div");
    metaEl.className = "color-meta";

    const codeEl = document.createElement("span");
    codeEl.textContent = code;

    const hexEl = document.createElement("span");
    hexEl.className = "color-hex";
    hexEl.textContent = data.hex || "";

    metaEl.append(codeEl, hexEl);
    info.append(nameEl, metaEl);
    card.append(swatch, info);
    fragment.appendChild(card);
  }

  els.colorGrid.appendChild(fragment);
}

async function fetchColors() {
  const q = els.searchInput.value.trim();
  const path = q ? `/colors/search?q=${encodeURIComponent(q)}` : "/colors";

  try {
    const data = await apiRequest(path);
    renderColors(data.colors);
  } catch (err) {
    els.resultCount.textContent = "Offline";
    showSnackbar(err.message);
  }
}

async function loadSingleColor(colorId) {
  try {
    const color = await apiRequest(`/colors/${encodeURIComponent(colorId)}`);
    els.detailSwatch.style.backgroundColor = color.hex;
    els.detailCode.textContent = color.code;
    els.detailName.textContent = color.name;
    els.detailHex.textContent = color.hex;
    els.detailDialog.showModal();
  } catch (err) {
    showSnackbar(err.message);
  }
}

function openAddDialog() {
  els.addError.hidden = true;
  els.addForm.reset();
  els.addPicker.value = "#D6C794";
  els.addHex.value = "#D6C794";
  els.addDialog.showModal();
  els.addCode.focus();
}

async function handleAddSubmit(event) {
  event.preventDefault();
  els.addError.hidden = true;

  try {
    const created = await apiRequest("/colors", {
      method: "POST",
      body: JSON.stringify({
        code: els.addCode.value.trim(),
        name: els.addName.value.trim(),
        hex: els.addHex.value.trim(),
      }),
    });
    els.addDialog.close();
    showSnackbar(`${created.code} gespeichert`);
    await fetchColors();
  } catch (err) {
    els.addError.textContent = err.message;
    els.addError.hidden = false;
  }
}

function setupBackdropClose(dialog) {
  dialog.addEventListener("click", (event) => {
    if (event.target === dialog) dialog.close();
  });
}

els.searchInput.addEventListener("input", () => {
  clearTimeout(searchTimer);
  searchTimer = setTimeout(fetchColors, 150);
});

els.openAddBtn.addEventListener("click", openAddDialog);
els.closeAddBtn.addEventListener("click", () => els.addDialog.close());
els.cancelAddBtn.addEventListener("click", () => els.addDialog.close());
els.addForm.addEventListener("submit", handleAddSubmit);

els.addPicker.addEventListener("input", () => {
  els.addHex.value = els.addPicker.value.toUpperCase();
});
els.addHex.addEventListener("input", () => {
  const clean = els.addHex.value.trim().replace(/^#/, "");
  if (/^[0-9a-fA-F]{6}$/.test(clean)) {
    els.addPicker.value = `#${clean}`;
  }
});

els.closeDetailBtn.addEventListener("click", () => els.detailDialog.close());
els.copyHexBtn.addEventListener("click", async () => {
  const hex = els.detailHex.textContent;
  try {
    await navigator.clipboard.writeText(hex);
    showSnackbar(`${hex} kopiert`);
  } catch {
    showSnackbar("Kopieren fehlgeschlagen");
  }
});

setupBackdropClose(els.addDialog);
setupBackdropClose(els.detailDialog);

fetchColors();
