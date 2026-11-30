const dialog = document.querySelector("#quick-nav");
document
  .querySelector(".command-trigger")
  .addEventListener("click", () => dialog.showModal());
document
  .querySelector("#close-nav")
  .addEventListener("click", () => dialog.close());
dialog
  .querySelectorAll("a")
  .forEach((link) => link.addEventListener("click", () => dialog.close()));
dialog.addEventListener("click", (event) => {
  if (event.target === dialog) {
    const rect = dialog.getBoundingClientRect();
    if (
      event.clientX < rect.left ||
      event.clientX > rect.right ||
      event.clientY < rect.top ||
      event.clientY > rect.bottom
    )
      dialog.close();
  }
});
document.addEventListener("keydown", (event) => {
  if (
    event.key === "/" &&
    !event.ctrlKey &&
    !event.metaKey &&
    !event.altKey &&
    !["INPUT", "TEXTAREA", "SELECT"].includes(document.activeElement.tagName) &&
    !document.activeElement.isContentEditable
  ) {
    event.preventDefault();
    if (!dialog.open) dialog.showModal();
  }
});
let toastTimeout;
async function copyText(text, success) {
  const toast = document.querySelector("#toast");
  try {
    await navigator.clipboard.writeText(text);
    toast.textContent = success;
  } catch {
    toast.textContent =
      "Copy unavailable. Please select and copy the text manually.";
  }
  toast.classList.add("visible");
  clearTimeout(toastTimeout);
  toastTimeout = setTimeout(() => toast.classList.remove("visible"), 3500);
}
document
  .querySelector("#copy-email")
  .addEventListener("click", () =>
    copyText("zjw70700870@163.com", "Email address copied."),
  );
document.querySelectorAll(".copy-citation").forEach((button) =>
  button.addEventListener("click", () => {
    const paper = button.closest(".paper");
    const authors = paper.querySelector(".authors").textContent.trim();
    const title = paper.querySelector("h3").textContent.replace("↗", "").trim();
    const venue = paper.querySelector(".paper-conference").textContent.trim();
    copyText(`${authors}. “${title}.” ${venue}.`, "Citation copied.");
  }),
);
document.querySelector("#year").textContent = new Date().getFullYear();
const sectionLinks = [...document.querySelectorAll(".site-header nav a")];
let navFramePending = false;
function updateNavigation() {
  let current = "";
  sectionLinks.forEach((link) => {
    if (document.querySelector(link.hash).getBoundingClientRect().top <= 170)
      current = link.hash;
  });
  sectionLinks.forEach((link) => {
    const active = link.hash === current;
    link.classList.toggle("active", active);
    if (active) link.setAttribute("aria-current", "location");
    else link.removeAttribute("aria-current");
  });
  navFramePending = false;
}
window.addEventListener(
  "scroll",
  () => {
    if (!navFramePending) {
      navFramePending = true;
      requestAnimationFrame(updateNavigation);
    }
  },
  { passive: true },
);
updateNavigation();
