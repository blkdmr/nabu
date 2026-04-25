"use strict";

/* ─── Mobile sidebar ─────────────────────────────────────────── */
const sidebar      = document.getElementById("sidebar");
const overlay      = document.getElementById("sidebarOverlay");
const navToggleBtn = document.getElementById("navToggle");

function openSidebar()  { sidebar.classList.add("open"); overlay.classList.add("open"); }
function closeSidebar() { sidebar.classList.remove("open"); overlay.classList.remove("open"); }

navToggleBtn?.addEventListener("click", () =>
  sidebar.classList.contains("open") ? closeSidebar() : openSidebar()
);
overlay?.addEventListener("click", closeSidebar);

/* ─── Nav section collapse / expand ─────────────────────────── */
document.querySelectorAll(".nav-section-toggle-btn, .nav-toggle-btn").forEach(btn => {
  btn.addEventListener("click", e => {
    e.preventDefault();
    btn.closest(".nav-section")?.classList.toggle("collapsed");
  });
});

// Auto-collapse all sections, then expand the one with the active link
document.querySelectorAll(".nav-section").forEach(section => {
  section.classList.add("collapsed");
});
const activeLink = document.querySelector(".nav-link.current, .nav-section-link.current");
if (activeLink) {
  let el = activeLink.closest(".nav-section");
  while (el) {
    el.classList.remove("collapsed");
    el = el.parentElement?.closest(".nav-section");
  }
}

/* ─── Active TOC link on scroll ─────────────────────────────── */
const tocLinks = document.querySelectorAll(".toc-sidebar .toc a");
const headings = [...document.querySelectorAll(".article h1, .article h2, .article h3, .article h4")];

if (tocLinks.length && headings.length) {
  const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        tocLinks.forEach(a => a.classList.remove("toc-active"));
        const active = [...tocLinks].find(a => a.getAttribute("href")?.endsWith("#" + entry.target.id));
        active?.classList.add("toc-active");
      }
    });
  }, { rootMargin: "-20% 0px -70% 0px" });

  headings.forEach(h => { if (h.id) observer.observe(h); });
}

/* ─── Copy-code button ───────────────────────────────────────── */
document.querySelectorAll(".codehilite, .article pre").forEach(block => {
  const btn = document.createElement("button");
  btn.className = "copy-btn";
  btn.textContent = "Copy";
  btn.style.cssText = [
    "position:absolute","top:10px","right:12px","padding:3px 10px",
    "font-size:.72rem","font-weight:600","border:1px solid rgba(255,255,255,.2)",
    "border-radius:5px","background:rgba(255,255,255,.08)","color:rgba(255,255,255,.7)",
    "cursor:pointer","transition:background .15s",
  ].join(";");

  const wrapper = block.tagName === "PRE" ? block.parentElement : block;
  if (wrapper && getComputedStyle(wrapper).position === "static") {
    wrapper.style.position = "relative";
  }
  (block.tagName === "PRE" ? block.parentElement : block)?.appendChild(btn);

  btn.addEventListener("click", async () => {
    const code = block.querySelector("pre")?.innerText ?? block.innerText;
    try {
      await navigator.clipboard.writeText(code);
      btn.textContent = "Copied!";
      setTimeout(() => { btn.textContent = "Copy"; }, 1800);
    } catch (_) {}
  });
});
