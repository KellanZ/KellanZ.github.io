const $ = (selector) => document.querySelector(selector);
const all = (selector) => Array.from(document.querySelectorAll(selector));
const root = document.documentElement;
const zh = root.lang === "zh-CN";
const tr = (en, cn) => zh ? cn : en;

function remember(key, value) {
  try { localStorage.setItem(key, value); } catch { /* Private browsing */ }
}

function setTool(id, icon, label) {
  const button = $(id);
  button.title = label;
  button.setAttribute("aria-label", label);
  button.querySelector("use").setAttribute("href", "#i-" + icon);
}

const landscape = $(".city img");
const daylightAlt = landscape.alt;
function theme(dark) {
  $(".city source").srcset = dark ? "assets/panorama.png" : "assets/bay.png";
  landscape.src = dark ? "assets/city.png" : "assets/coast.png";
  landscape.alt = dark ? landscape.dataset.night : daylightAlt;
  root.dataset.theme = dark ? "dark" : "light";
  $('meta[name="theme-color"]').content = dark ? "#0b1229" : "#f2f9fc";
  if (dark) setTool("#theme", "sun", tr("Light theme", "浅色模式"));
  else setTool("#theme", "moon", tr("Dark theme", "深色模式"));
}
theme(root.dataset.theme === "dark");
$("#theme").onclick = () => {
  theme(root.dataset.theme !== "dark");
  remember("theme", root.dataset.theme);
};

const reduced = matchMedia("(prefers-reduced-motion: reduce)");
function motion(paused) {
  root.classList.toggle("paused", paused);
  root.classList.toggle("play", !paused);
  if (paused) setTool("#motion", "play", tr("Play animation", "播放动画"));
  else setTool("#motion", "pause", tr("Pause animation", "暂停动画"));
}
let paused = false;
try { paused = localStorage.getItem("paused") === "true"; } catch {}
motion(paused || reduced.matches);
reduced.addEventListener("change", () => motion(paused || reduced.matches));
$("#motion").onclick = () => {
  paused = !root.classList.contains("paused");
  remember("paused", paused);
  motion(paused);
};

const menu = $("#menu");
const navigation = $("#links");
const navLinks = all("#links a");

function showMenu(open) {
  menu.setAttribute("aria-expanded", String(open));
  navigation.classList.toggle("open", open);
}
menu.onclick = () => showMenu(!navigation.classList.contains("open"));
document.addEventListener("click", (e) => {
  if (!menu.contains(e.target)) showMenu(false);
});
document.addEventListener("focusin", (e) => {
  if (!menu.contains(e.target) && !navigation.contains(e.target)) showMenu(false);
});

function updateSection() {
  const atBottom = window.scrollY + innerHeight >= root.scrollHeight - 2;
  const target = document.getElementById(location.hash.slice(1));
  const destination = target?.closest("section")?.id;
  const selected = navLinks.find(link => link.hash === "#" + destination);
  const active = atBottom ? (selected && target.getBoundingClientRect().top > 0 ? selected : navLinks.at(-1))
    : navLinks.filter(link => $(link.hash).getBoundingClientRect().top <= 140).at(-1);
  for (const link of navLinks) {
    if (active === link) link.setAttribute("aria-current", "location");
    else link.removeAttribute("aria-current");
  }
  $(".language").hash = active?.hash || "";
}
let scheduled = false;
window.addEventListener("scroll", () => {
  if (scheduled) return;
  scheduled = true;
  requestAnimationFrame(() => {
    updateSection();
    scheduled = false;
  });
}, {passive: true});
window.addEventListener("pageshow", updateSection);
window.addEventListener("hashchange", updateSection);

const preview = $("#preview");
function showImage(image, city) {
  const picture = preview.querySelector("img");
  picture.src = image.currentSrc || image.src;
  picture.alt = image.alt;
  $("#caption").textContent = image.alt;
  preview.classList.remove("zoomed");
  preview.classList.toggle("city-art", city);
  preview.showModal();
}
preview.querySelector(".zoom img").onclick = (event) => {
  if (preview.classList.contains("city-art")) return;
  const region = event.target.parentElement;
  const x = event.offsetX / event.target.clientWidth;
  const y = event.offsetY / event.target.clientHeight;
  if (preview.classList.toggle("zoomed")) {
    region.scrollLeft = x * region.scrollWidth - region.clientWidth / 2;
    region.scrollTop = y * region.scrollHeight - region.clientHeight / 2;
  }
};
for (const link of all(".figure")) {
  link.onclick = (event) => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    showImage(link.querySelector("img"), false);
  };
}
$("#view-city").onclick = () => showImage($(".city img"), true);
for (const dialog of all("dialog")) {
  dialog.addEventListener("click", event => {
    if (event.target !== dialog) return;
    const r = dialog.getBoundingClientRect();
    if (event.clientX < r.left || event.clientX > r.right ||
        event.clientY < r.top || event.clientY > r.bottom) dialog.close();
  });
}

// Search the actual static text, so edits to a paper also update its search result.
const finder = $("#finder");
const term = $("#term");
const results = $("#matches");
const entries = all("#about, .paper, .rows li, #contact").map((item) => {
  const heading = item.querySelector("h1,h2,h3").textContent;
  const extra = item.querySelector(".venue, .date")?.textContent || "";
  const section = item.closest("section").querySelector("h2")?.textContent || "Kellan";
  const label = extra ? extra + " · " + heading : heading;
  return {id: item.id, label, text: (section + " " + item.textContent + " " + item.id).toLowerCase()};
});

function search() {
  const query = term.value.trim().toLowerCase().split(/\s+/);
  const matches = entries.filter(item => query.every(word => item.text.includes(word)));
  results.replaceChildren();
  for (const item of matches) {
    const link = document.createElement("a");
    link.href = "#" + item.id;
    link.textContent = item.label;
    link.onclick = () => finder.close();
    results.append(link);
  }
  if (!matches.length) results.textContent = tr("No matches found.", "没有找到相关内容。");
}
function openSearch() {
  showMenu(false);
  term.value = "";
  search();
  finder.showModal();
  term.focus();
}
term.oninput = search;
term.onkeydown = (e) => {
  if (e.key === "Enter" && !e.isComposing) results.querySelector("a")?.click();
  if (e.key === "ArrowDown") results.querySelector("a")?.focus();
};
$("#search").onclick = openSearch;
document.addEventListener("keydown", (e) => {
  if (e.key === "Escape" && navigation.classList.contains("open")) {
    showMenu(false);
    menu.focus();
  }
  if (e.key === "/" && !e.ctrlKey && !e.metaKey && !e.altKey &&
      !e.target.matches("input, textarea, [contenteditable]") && !$("dialog[open]")) {
    e.preventDefault();
    openSearch();
  }
});

let toastTimeout;
for (const button of all("[data-copy]")) {
  button.onclick = async () => {
    const text = button.dataset.copy;
    try {
      await navigator.clipboard.writeText(text);
    } catch {
      window.prompt(tr("Copy this text", "请复制以下内容"), text);
      return;
    }
    const toast = $("#toast");
    toast.textContent = tr("Copied to clipboard", "已复制到剪贴板");
    clearTimeout(toastTimeout);
    toastTimeout = setTimeout(() => { toast.textContent = ""; }, 2400);
  };
}
