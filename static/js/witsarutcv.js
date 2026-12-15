// ===== Witsarut CV – interactions =====
document.addEventListener("DOMContentLoaded", () => {
  const $ = (sel) => document.querySelector(sel);
  const $$ = (sel) => document.querySelectorAll(sel);

  // ---- Toast ----
  const toast = $("#toast");
  let toastTimer;
  function showToast(msg) {
    toast.textContent = msg;
    toast.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toast.classList.remove("show"), 2200);
  }

  // ---- localStorage helpers (อาจใช้ไม่ได้ในบางเบราว์เซอร์) ----
  const store = {
    get(k) { try { return localStorage.getItem(k); } catch { return null; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch {} },
  };

  // ---- Dark mode ----
  const themeBtn = $("#themeToggle");
  if (store.get("cv-theme") === "dark") document.body.classList.add("dark");
  themeBtn.addEventListener("click", () => {
    document.body.classList.toggle("dark");
    const dark = document.body.classList.contains("dark");
    store.set("cv-theme", dark ? "dark" : "light");
    themeBtn.querySelector("span").textContent = dark ? "☀️" : "🌙";
  });

  // ---- Profile views counter ----
  const views = Number(store.get("cv-views") || 0) + 1;
  store.set("cv-views", views);
  animateNumber($("#viewCount"), views);

  function animateNumber(el, target) {
    let n = 0;
    const step = Math.max(1, Math.ceil(target / 30));
    const t = setInterval(() => {
      n = Math.min(target, n + step);
      el.textContent = n;
      if (n >= target) clearInterval(t);
    }, 20);
  }

  // ---- Connect button ----
  const connectBtn = $("#connectBtn");
  connectBtn.addEventListener("click", () => {
    const pending = connectBtn.classList.toggle("done");
    connectBtn.textContent = pending ? "✓ Pending" : "+ Connect";
    showToast(pending ? "ส่งคำขอเชื่อมต่อแล้ว" : "ยกเลิกคำขอเชื่อมต่อแล้ว");
  });

  // ---- Message / Contact modal ----
  const modal = $("#contactModal");
  const openModal = (e) => { e && e.preventDefault(); modal.classList.remove("hidden"); };
  $("#contactLink").addEventListener("click", openModal);
  $("#messageBtn").addEventListener("click", openModal);
  $("#closeModal").addEventListener("click", () => modal.classList.add("hidden"));
  modal.addEventListener("click", (e) => { if (e.target === modal) modal.classList.add("hidden"); });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") modal.classList.add("hidden"); });

  // ---- About: see more / see less ----
  $$(".see-more").forEach((btn) => {
    btn.addEventListener("click", () => {
      const target = document.getElementById(btn.dataset.target);
      const collapsed = target.classList.toggle("clamp");
      btn.textContent = collapsed ? "…see more" : "see less";
    });
  });

  // ---- Skills: show all ----
  const showAll = $("#showAllSkills");
  const total = $$(".skill").length;
  showAll.addEventListener("click", () => {
    const extras = $$(".skill.extra");
    const hidden = extras[0] && extras[0].classList.contains("hidden");
    extras.forEach((li) => li.classList.toggle("hidden", !hidden));
    showAll.textContent = hidden ? "Show less ↑" : `Show all ${total} skills →`;
  });

  // ---- Endorse skills ----
  $$(".endorse").forEach((btn) => {
    btn.addEventListener("click", () => {
      const count = btn.closest(".skill").querySelector(".count");
      const endorsed = btn.classList.toggle("done");
      count.textContent = Number(count.textContent) + (endorsed ? 1 : -1);
      btn.textContent = endorsed ? "✓ Endorsed" : "Endorse";
    });
  });

  // ---- Copy profile link ----
  $("#copyUrl").addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(window.location.href);
      showToast("คัดลอกลิงก์แล้ว");
    } catch {
      showToast(window.location.href);
    }
  });

  // ---- Search within page ----
  const items = $$(".searchable");
  $("#searchInput").addEventListener("input", (e) => {
    const q = e.target.value.trim().toLowerCase();
    let first = null;
    items.forEach((el) => {
      el.classList.remove("match", "dim");
      if (!q) return;
      if (el.textContent.toLowerCase().includes(q)) {
        el.classList.add("match");
        if (el.classList.contains("hidden")) el.classList.remove("hidden");
        if (!first) first = el;
      } else {
        el.classList.add("dim");
      }
    });
    if (first) first.scrollIntoView({ behavior: "smooth", block: "center" });
  });

  // ---- Navbar active link on scroll ----
  const navLinks = $$(".nav-links a");
  const sections = [...navLinks].map((a) => document.querySelector(a.getAttribute("href")));
  window.addEventListener("scroll", () => {
    let current = 0;
    sections.forEach((s, i) => { if (s && s.getBoundingClientRect().top < 120) current = i; });
    navLinks.forEach((a, i) => a.parentElement.classList.toggle("active", i === current));
  });

  // ---- Fade-in cards on scroll ----
  const cards = $$(".main-col .card");
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (en.isIntersecting) { en.target.classList.add("visible"); io.unobserve(en.target); }
      });
    }, { threshold: 0.08 });
    cards.forEach((c) => { c.classList.add("reveal"); io.observe(c); });
  }
});
