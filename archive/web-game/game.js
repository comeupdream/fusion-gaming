/* ============================================================
 * FUSION LAB — mix science, forge the impossible
 * Vanilla JS, no dependencies. Drop-and-fuse alchemy with a
 * sci-fi physics flavor: heat, light, magnets, plasma, lasers,
 * mirrors, fusion cores, and beyond.
 * ========================================================== */

/* --------- Elements ---------
 * tier 0 = starter (always unlocked)
 * tier 1-4 = unlocked via discovery
 * color drives the card glow.
 */
const ELEMENTS = {
  // Tier 0 — Primitives
  energy:   { name: "Energy",    icon: "⚡",  tier: 0, color: "#fbbf24" },
  photon:   { name: "Photon",    icon: "💡",  tier: 0, color: "#fde047" },
  magnet:   { name: "Magnet",    icon: "🧲",  tier: 0, color: "#f87171" },
  wave:     { name: "Wave",      icon: "〰️",  tier: 0, color: "#60a5fa" },
  water:    { name: "Water",     icon: "💧",  tier: 0, color: "#38bdf8" },
  air:      { name: "Air",       icon: "💨",  tier: 0, color: "#cbd5e1" },
  metal:    { name: "Metal",     icon: "⚙️",  tier: 0, color: "#a1a1aa" },
  mirror:   { name: "Mirror",    icon: "🪞",  tier: 0, color: "#e5e7eb" },

  // Tier 1 — Basic phenomena
  fire:     { name: "Fire",           icon: "🔥",  tier: 1, color: "#f97316" },
  steam:    { name: "Steam",          icon: "☁️",  tier: 1, color: "#d1d5db" },
  molten:   { name: "Molten Metal",   icon: "🌋",  tier: 1, color: "#ef4444" },
  laser:    { name: "Laser",          icon: "🔆",  tier: 1, color: "#ef4444" },
  beam:     { name: "Light Beam",     icon: "✨",  tier: 1, color: "#fef08a" },
  rainbow:  { name: "Rainbow",        icon: "🌈",  tier: 1, color: "#a78bfa" },
  field:    { name: "Magnetic Field", icon: "🌀",  tier: 1, color: "#c084fc" },
  sound:    { name: "Sound",          icon: "🔊",  tier: 1, color: "#818cf8" },
  ripple:   { name: "Ripple",         icon: "🌊",  tier: 1, color: "#22d3ee" },
  radio:    { name: "Radio Wave",     icon: "📡",  tier: 1, color: "#4ade80" },
  prism:    { name: "Prism",          icon: "🔺",  tier: 1, color: "#f472b6" },
  wind:     { name: "Wind",           icon: "🌬️",  tier: 1, color: "#bfdbfe" },
  frost:    { name: "Frost",          icon: "❄️",  tier: 1, color: "#bae6fd" },

  // Tier 2 — Engineered phenomena
  plasma:      { name: "Plasma",         icon: "⚛️",  tier: 2, color: "#f0abfc" },
  hologram:    { name: "Hologram",       icon: "👻",  tier: 2, color: "#67e8f9" },
  turbine:     { name: "Turbine",        icon: "🌪️",  tier: 2, color: "#94a3b8" },
  em_pulse:    { name: "EM Pulse",       icon: "💥",  tier: 2, color: "#fbbf24" },
  signal:      { name: "Signal",         icon: "📶",  tier: 2, color: "#86efac" },
  aurora:      { name: "Aurora",         icon: "🎆",  tier: 2, color: "#5eead4" },
  obsidian:    { name: "Obsidian",       icon: "🖤",  tier: 2, color: "#18181b" },
  resonance:   { name: "Resonance",      icon: "🎵",  tier: 2, color: "#a5b4fc" },
  lightning:   { name: "Lightning",      icon: "⚡️",  tier: 2, color: "#facc15" },
  inferno:     { name: "Inferno",        icon: "🌋",  tier: 2, color: "#dc2626" },
  ocean:       { name: "Ocean",          icon: "🌊",  tier: 2, color: "#0284c7" },
  ice:         { name: "Ice",            icon: "🧊",  tier: 2, color: "#7dd3fc" },

  // Tier 3 — Exotic tech
  fusion_core: { name: "Fusion Core",     icon: "☀️",  tier: 3, color: "#fde047" },
  tesla_coil:  { name: "Tesla Coil",      icon: "🗼",  tier: 3, color: "#38bdf8" },
  force_field: { name: "Force Field",     icon: "🛡️",  tier: 3, color: "#2dd4bf" },
  cutter:      { name: "Diamond Cutter",  icon: "💎",  tier: 3, color: "#a5f3fc" },
  star_frag:   { name: "Star Fragment",   icon: "⭐",  tier: 3, color: "#fde68a" },
  storm:       { name: "Storm",           icon: "⛈️",  tier: 3, color: "#64748b" },
  crystal:     { name: "Energy Crystal",  icon: "🔮",  tier: 3, color: "#d946ef" },
  railgun:     { name: "Railgun",         icon: "🎯",  tier: 3, color: "#fb7185" },

  // Tier 4 — Cosmic scale
  antimatter:  { name: "Antimatter",      icon: "🌑",  tier: 4, color: "#7c3aed" },
  singularity: { name: "Singularity",     icon: "🕳️",  tier: 4, color: "#000000" },
  black_hole:  { name: "Black Hole",      icon: "⚫",  tier: 4, color: "#1e1b4b" },
  reality:     { name: "Reality Engine",  icon: "🎛️",  tier: 4, color: "#f0abfc" },
  big_bang:    { name: "Big Bang",        icon: "💫",  tier: 4, color: "#fef9c3" },
  universe:    { name: "Universe",        icon: "🌌",  tier: 4, color: "#c084fc" },
};

/* --------- Recipes --------- */
const RECIPES_RAW = [
  // Tier 1
  ["energy", "air",     "fire"],
  ["energy", "water",   "steam"],
  ["energy", "metal",   "molten"],
  ["energy", "photon",  "laser"],
  ["photon", "mirror",  "beam"],
  ["photon", "water",   "rainbow"],
  ["magnet", "metal",   "field"],
  ["wave",   "air",     "sound"],
  ["wave",   "water",   "ripple"],
  ["wave",   "magnet",  "radio"],
  ["mirror", "mirror",  "prism"],
  ["air",    "air",     "wind"],
  ["water",  "air",     "frost"],

  // Tier 2
  ["fire",    "energy",  "plasma"],
  ["laser",   "mirror",  "hologram"],
  ["steam",   "metal",   "turbine"],
  ["field",   "wave",    "em_pulse"],
  ["radio",   "photon",  "signal"],
  ["rainbow", "beam",    "aurora"],
  ["molten",  "water",   "obsidian"],
  ["sound",   "wave",    "resonance"],
  ["field",   "metal",   "lightning"],
  ["fire",    "fire",    "inferno"],
  ["water",   "water",   "ocean"],
  ["frost",   "water",   "ice"],
  ["beam",    "prism",   "rainbow"],
  ["laser",   "prism",   "aurora"],

  // Tier 3
  ["plasma",      "magnet",     "fusion_core"],
  ["em_pulse",    "turbine",    "tesla_coil"],
  ["hologram",    "beam",       "force_field"],
  ["obsidian",    "laser",      "cutter"],
  ["plasma",      "fusion_core","star_frag"],
  ["lightning",   "wind",       "storm"],
  ["resonance",   "obsidian",   "crystal"],
  ["lightning",   "metal",      "railgun"],
  ["aurora",      "plasma",     "star_frag"],
  ["ice",         "laser",      "cutter"],
  ["ocean",       "storm",      "tesla_coil"],

  // Tier 4 — Cosmic
  ["fusion_core", "star_frag",    "antimatter"],
  ["antimatter",  "fusion_core",  "singularity"],
  ["singularity", "star_frag",    "black_hole"],
  ["tesla_coil",  "force_field",  "reality"],
  ["reality",     "black_hole",   "big_bang"],
  ["big_bang",    "singularity",  "universe"],
  ["crystal",     "fusion_core",  "reality"],
  ["cutter",      "star_frag",    "antimatter"],
];

/* Normalize: lookup table keyed by sorted pair. */
const RECIPES = {};
for (const [a, b, r] of RECIPES_RAW) {
  const key = [a, b].sort().join("+");
  RECIPES[key] = r;
}

function lookupRecipe(a, b) {
  return RECIPES[[a, b].sort().join("+")] || null;
}

/* --------- State --------- */
const SAVE_KEY = "fusion-lab-save-v1";
const state = {
  discovered: new Set(),
  slotA: null,
  slotB: null,
  lastDiscovered: null,
  tierFilter: "all",
};

function save() {
  try {
    localStorage.setItem(SAVE_KEY, JSON.stringify([...state.discovered]));
  } catch (e) { /* ignore */ }
}

function load() {
  try {
    const raw = localStorage.getItem(SAVE_KEY);
    if (raw) {
      const arr = JSON.parse(raw);
      for (const id of arr) if (ELEMENTS[id]) state.discovered.add(id);
    }
  } catch (e) { /* ignore */ }
  // Tier 0 is always available
  for (const [id, el] of Object.entries(ELEMENTS)) {
    if (el.tier === 0) state.discovered.add(id);
  }
}

/* --------- Rendering --------- */
const $ = (sel) => document.querySelector(sel);
const els = {
  palette:   $("#elementList"),
  codex:     $("#codexList"),
  tierTabs:  $("#tierTabs"),
  slotA:     document.querySelector('[data-slot="a"]'),
  slotB:     document.querySelector('[data-slot="b"]'),
  fuseBtn:   $("#fuseBtn"),
  clearBtn:  $("#clearBtn"),
  reactor:   $("#reactor"),
  log:       $("#log"),
  toast:     $("#toast"),
  discoveredCount: $("#discoveredCount"),
  totalCount:      $("#totalCount"),
  tierReached:     $("#tierReached"),
  progressBar:     $("#progressBar"),
  hintBtn:   $("#hintBtn"),
  resetBtn:  $("#resetBtn"),
};

function hexToRgba(hex, a) {
  const h = hex.replace("#", "");
  const n = parseInt(h.length === 3 ? h.split("").map(c => c + c).join("") : h, 16);
  const r = (n >> 16) & 255, g = (n >> 8) & 255, b = n & 255;
  return `rgba(${r},${g},${b},${a})`;
}

function makeElCard(id, opts = {}) {
  const el = ELEMENTS[id];
  const div = document.createElement("div");
  div.className = "el";
  div.dataset.id = id;
  div.draggable = !opts.locked;
  div.style.setProperty("--el-color", el.color);
  div.style.setProperty("--el-color-faded", hexToRgba(el.color, 0.3));
  if (opts.locked) div.classList.add("locked");
  if (opts.isNew) div.classList.add("new");
  div.innerHTML = `
    <div class="icon">${opts.locked ? "❔" : el.icon}</div>
    <div class="name">${opts.locked ? "???" : el.name}</div>
  `;
  if (!opts.locked) {
    div.addEventListener("dragstart", (e) => {
      e.dataTransfer.setData("text/elid", id);
      e.dataTransfer.effectAllowed = "copy";
    });
    div.addEventListener("click", () => quickFill(id));
  }
  return div;
}

function renderPalette() {
  els.palette.innerHTML = "";
  const ids = [...state.discovered].sort((a, b) => {
    const ta = ELEMENTS[a].tier, tb = ELEMENTS[b].tier;
    if (ta !== tb) return ta - tb;
    return ELEMENTS[a].name.localeCompare(ELEMENTS[b].name);
  });
  for (const id of ids) {
    els.palette.appendChild(makeElCard(id, { isNew: id === state.lastDiscovered }));
  }
  els.discoveredCount.textContent = state.discovered.size;
  els.totalCount.textContent = Object.keys(ELEMENTS).length;
  const maxTier = Math.max(...[...state.discovered].map((id) => ELEMENTS[id].tier));
  els.tierReached.textContent = ["I", "II", "III", "IV", "V"][maxTier];
  const pct = (state.discovered.size / Object.keys(ELEMENTS).length) * 100;
  els.progressBar.style.width = pct + "%";
}

function renderCodex() {
  els.codex.innerHTML = "";
  const tierFilter = state.tierFilter;
  const ids = Object.keys(ELEMENTS).sort((a, b) => {
    const ta = ELEMENTS[a].tier, tb = ELEMENTS[b].tier;
    if (ta !== tb) return ta - tb;
    return ELEMENTS[a].name.localeCompare(ELEMENTS[b].name);
  });
  for (const id of ids) {
    if (tierFilter !== "all" && ELEMENTS[id].tier !== +tierFilter) continue;
    const discovered = state.discovered.has(id);
    els.codex.appendChild(makeElCard(id, { locked: !discovered }));
  }
}

function renderTierTabs() {
  els.tierTabs.innerHTML = "";
  const tabs = [["all", "ALL"], ["0", "I"], ["1", "II"], ["2", "III"], ["3", "IV"], ["4", "V"]];
  for (const [key, label] of tabs) {
    const d = document.createElement("div");
    d.className = "tier-tab" + (state.tierFilter === key ? " active" : "");
    d.textContent = label;
    d.addEventListener("click", () => {
      state.tierFilter = key;
      renderTierTabs();
      renderCodex();
    });
    els.tierTabs.appendChild(d);
  }
}

/* --------- Slots & fusing --------- */
function fillSlot(slotName, id) {
  const slot = slotName === "a" ? els.slotA : els.slotB;
  slot.classList.add("filled");
  slot.innerHTML = "";
  const el = ELEMENTS[id];
  const card = document.createElement("div");
  card.className = "el";
  card.style.setProperty("--el-color", el.color);
  card.style.setProperty("--el-color-faded", hexToRgba(el.color, 0.3));
  card.innerHTML = `<div class="icon">${el.icon}</div><div class="name">${el.name}</div>`;
  card.title = "Click to remove";
  card.addEventListener("click", () => clearSlot(slotName));
  slot.appendChild(card);
  if (slotName === "a") state.slotA = id;
  else state.slotB = id;
  updateFuseButton();
}

function clearSlot(slotName) {
  const slot = slotName === "a" ? els.slotA : els.slotB;
  slot.classList.remove("filled");
  slot.innerHTML = `<div class="slot-label">Slot ${slotName.toUpperCase()}</div>`;
  if (slotName === "a") state.slotA = null;
  else state.slotB = null;
  updateFuseButton();
}

function clearSlots() {
  clearSlot("a");
  clearSlot("b");
}

function quickFill(id) {
  if (!state.slotA) fillSlot("a", id);
  else if (!state.slotB) fillSlot("b", id);
}

function updateFuseButton() {
  els.fuseBtn.disabled = !(state.slotA && state.slotB);
}

function fuse() {
  if (!state.slotA || !state.slotB) return;
  const a = state.slotA, b = state.slotB;
  const result = lookupRecipe(a, b);
  els.reactor.classList.add("fusing");
  spawnSparks(els.reactor, ELEMENTS[a].color, ELEMENTS[b].color, result ? "#ffffff" : "#ef4444");
  setTimeout(() => els.reactor.classList.remove("fusing"), 700);

  if (result) {
    const alreadyKnown = state.discovered.has(result);
    state.discovered.add(result);
    state.lastDiscovered = alreadyKnown ? null : result;
    save();
    const rEl = ELEMENTS[result];
    if (!alreadyKnown) {
      showToast(`DISCOVERY`, `${rEl.icon} ${rEl.name} (Tier ${["I","II","III","IV","V"][rEl.tier]})`, rEl.color);
      logLine(`<strong>${rEl.icon} ${rEl.name}</strong> synthesized from ${ELEMENTS[a].icon} ${ELEMENTS[a].name} + ${ELEMENTS[b].icon} ${ELEMENTS[b].name}`, "discovery");
    } else {
      logLine(`Recombined into ${rEl.icon} ${rEl.name} (already known).`);
    }
    renderPalette();
    renderCodex();
  } else {
    logLine(`${ELEMENTS[a].icon} ${ELEMENTS[a].name} + ${ELEMENTS[b].icon} ${ELEMENTS[b].name} — nothing reacts.`, "fail");
  }
  clearSlots();
}

/* --------- Sparks --------- */
function spawnSparks(container, c1, c2, c3) {
  const rect = container.getBoundingClientRect();
  const cx = rect.width / 2;
  const cy = rect.height / 2;
  const colors = [c1, c2, c3];
  const count = 40;
  for (let i = 0; i < count; i++) {
    const s = document.createElement("div");
    s.className = "spark";
    const angle = (i / count) * Math.PI * 2 + Math.random() * 0.3;
    const dist = 80 + Math.random() * 200;
    s.style.left = cx + "px";
    s.style.top = cy + "px";
    s.style.setProperty("--dx", Math.cos(angle) * dist + "px");
    s.style.setProperty("--dy", Math.sin(angle) * dist + "px");
    s.style.setProperty("--spark-c", colors[i % colors.length]);
    container.appendChild(s);
    setTimeout(() => s.remove(), 1000);
  }
}

/* --------- Toast --------- */
function showToast(title, msg, color) {
  els.toast.innerHTML = `<span class="toast-title" style="color:${color || "#5eead4"}">${title}</span> ${msg}`;
  els.toast.style.borderColor = color || "#5eead4";
  els.toast.style.boxShadow = `0 0 40px ${hexToRgba(color || "#5eead4", 0.5)}`;
  els.toast.classList.add("show");
  clearTimeout(showToast._t);
  showToast._t = setTimeout(() => els.toast.classList.remove("show"), 3000);
}

function logLine(html, cls = "") {
  const div = document.createElement("div");
  div.className = "log-entry " + cls;
  div.innerHTML = html;
  els.log.prepend(div);
  while (els.log.children.length > 40) els.log.lastChild.remove();
}

/* --------- Drop zones --------- */
function wireSlot(slot, name) {
  slot.addEventListener("dragover", (e) => {
    e.preventDefault();
    slot.classList.add("dragover");
  });
  slot.addEventListener("dragleave", () => slot.classList.remove("dragover"));
  slot.addEventListener("drop", (e) => {
    e.preventDefault();
    slot.classList.remove("dragover");
    const id = e.dataTransfer.getData("text/elid");
    if (id && ELEMENTS[id] && state.discovered.has(id)) {
      fillSlot(name, id);
    }
  });
}

/* --------- Hints --------- */
function giveHint() {
  // Find a recipe that uses only discovered elements but produces an undiscovered result.
  const candidates = [];
  for (const [a, b, r] of RECIPES_RAW) {
    if (state.discovered.has(a) && state.discovered.has(b) && !state.discovered.has(r)) {
      candidates.push([a, b, r]);
    }
  }
  if (candidates.length === 0) {
    showToast("NO HINTS", "You've exhausted every known reaction. Combine tier-IV creations for cosmic results.", "#a78bfa");
    return;
  }
  const [a, b, r] = candidates[Math.floor(Math.random() * candidates.length)];
  showToast("HINT", `Try ${ELEMENTS[a].icon} ${ELEMENTS[a].name} + ${ELEMENTS[b].icon} ${ELEMENTS[b].name}`, "#fbbf24");
}

/* --------- Reset --------- */
function resetAll() {
  if (!confirm("Erase all discoveries? Your palette will return to the 8 starter elements.")) return;
  localStorage.removeItem(SAVE_KEY);
  state.discovered.clear();
  for (const [id, el] of Object.entries(ELEMENTS)) {
    if (el.tier === 0) state.discovered.add(id);
  }
  state.lastDiscovered = null;
  clearSlots();
  renderPalette();
  renderCodex();
  logLine("Lab reset. Good luck, scientist.");
}

/* --------- Background canvas (floating particles + faint starfield) --------- */
function startBackground() {
  const canvas = document.getElementById("bg");
  const ctx = canvas.getContext("2d");
  let w, h, stars, particles;
  function resize() {
    w = canvas.width = window.innerWidth;
    h = canvas.height = window.innerHeight;
    stars = Array.from({ length: 120 }, () => ({
      x: Math.random() * w, y: Math.random() * h,
      r: Math.random() * 1.2 + 0.2,
      a: Math.random() * 0.6 + 0.2,
      tw: Math.random() * 0.02 + 0.005,
    }));
    particles = Array.from({ length: 30 }, () => ({
      x: Math.random() * w, y: Math.random() * h,
      vx: (Math.random() - 0.5) * 0.3,
      vy: (Math.random() - 0.5) * 0.3,
      r: Math.random() * 2 + 1,
      hue: Math.random() * 360,
    }));
  }
  resize();
  window.addEventListener("resize", resize);

  let t = 0;
  function frame() {
    t += 1;
    ctx.clearRect(0, 0, w, h);
    // stars
    for (const s of stars) {
      s.a += Math.sin(t * s.tw) * 0.002;
      ctx.globalAlpha = Math.max(0.1, Math.min(1, s.a));
      ctx.fillStyle = "#fff";
      ctx.beginPath();
      ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
      ctx.fill();
    }
    // drifting particles
    for (const p of particles) {
      p.x += p.vx; p.y += p.vy;
      if (p.x < -20) p.x = w + 20;
      if (p.x > w + 20) p.x = -20;
      if (p.y < -20) p.y = h + 20;
      if (p.y > h + 20) p.y = -20;
      ctx.globalAlpha = 0.25;
      const grad = ctx.createRadialGradient(p.x, p.y, 0, p.x, p.y, 40);
      grad.addColorStop(0, `hsla(${p.hue}, 80%, 70%, 0.6)`);
      grad.addColorStop(1, "transparent");
      ctx.fillStyle = grad;
      ctx.beginPath();
      ctx.arc(p.x, p.y, 40, 0, Math.PI * 2);
      ctx.fill();
    }
    ctx.globalAlpha = 1;
    requestAnimationFrame(frame);
  }
  frame();
}

/* --------- Wire up --------- */
function init() {
  load();
  wireSlot(els.slotA, "a");
  wireSlot(els.slotB, "b");
  els.fuseBtn.addEventListener("click", fuse);
  els.clearBtn.addEventListener("click", clearSlots);
  els.hintBtn.addEventListener("click", giveHint);
  els.resetBtn.addEventListener("click", resetAll);

  // Keyboard: Enter to fuse, Esc to clear
  document.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && state.slotA && state.slotB) fuse();
    else if (e.key === "Escape") clearSlots();
  });

  renderTierTabs();
  renderPalette();
  renderCodex();
  updateFuseButton();
  startBackground();

  // Friendly first-run tip
  if (state.discovered.size <= 8) {
    setTimeout(() => {
      showToast("TIP", "Drag two elements into the reactor. Click FUSE to mix.", "#a78bfa");
    }, 800);
  }
}

document.addEventListener("DOMContentLoaded", init);
