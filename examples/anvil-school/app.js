/* Anvil Public Matriculation School — Shared Interactive Runtime */
(function () {
  const prefersReduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function applyTheme(theme) {
    const t = theme || localStorage.getItem("anvil_theme") || "institutional-navy";
    document.documentElement.setAttribute("data-theme", t);
    try { localStorage.setItem("anvil_theme", t); } catch (e) {}
    document.querySelectorAll("select[data-theme-select]").forEach((sel) => {
      sel.value = t;
    });
    const status = document.getElementById("status-region");
    if (status) status.textContent = "Theme set to " + t;
  }

  window.setTheme = function (theme) {
    applyTheme(theme);
  };

  window.toggleMobileMenu = function () {
    const drawer = document.getElementById("mobile-drawer");
    const btn = document.getElementById("mobile-menu-btn");
    if (!drawer || !btn) return;
    const open = drawer.classList.toggle("open");
    btn.setAttribute("aria-expanded", open ? "true" : "false");
  };

  window.toggleFlipCard = function (btn) {
    const card = btn.closest(".flip-card");
    if (!card) return;
    const flipped = card.classList.toggle("is-flipped");
    btn.setAttribute("aria-pressed", flipped ? "true" : "false");
  };

  window.switchTab = function (btn, groupSelector) {
    const container = groupSelector ? document.querySelector(groupSelector) : btn.closest("[data-tabs]");
    if (!container) return;
    const targetId = btn.getAttribute("aria-controls");
    container.querySelectorAll('[role="tab"]').forEach((t) => {
      t.setAttribute("aria-selected", t === btn ? "true" : "false");
    });
    container.querySelectorAll('[role="tabpanel"]').forEach((panel) => {
      panel.hidden = panel.id !== targetId;
    });
  };

  window.addEventListener("scroll", () => {
    const topbar = document.getElementById("topbar");
    if (topbar) topbar.classList.toggle("is-scrolled", window.scrollY > 24);
  }, { passive: true });

  window.addEventListener("resize", () => {
    if (window.innerWidth > 1024) {
      const drawer = document.getElementById("mobile-drawer");
      const btn = document.getElementById("mobile-menu-btn");
      if (drawer && drawer.classList.contains("open")) {
        drawer.classList.remove("open");
        if (btn) btn.setAttribute("aria-expanded", "false");
      }
    }
  }, { passive: true });

  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") {
      const drawer = document.getElementById("mobile-drawer");
      const btn = document.getElementById("mobile-menu-btn");
      if (drawer && drawer.classList.contains("open")) {
        drawer.classList.remove("open");
        if (btn) btn.setAttribute("aria-expanded", "false");
      }
    }
  });

  if (!prefersReduced) {
    document.querySelectorAll(".card-3d").forEach((card) => {
      card.addEventListener("pointermove", (e) => {
        const rect = card.getBoundingClientRect();
        const x = (e.clientX - rect.left) / rect.width - 0.5;
        const y = (e.clientY - rect.top) / rect.height - 0.5;
        card.style.transform = `rotateX(${(-y * 4).toFixed(2)}deg) rotateY(${(x * 4).toFixed(2)}deg)`;
      });
      card.addEventListener("pointerleave", () => {
        card.style.transform = "";
      });
    });
  }

  const obs = new IntersectionObserver((entries) => {
    entries.forEach((ent) => {
      if (ent.isIntersecting) ent.target.classList.add("is-visible");
    });
  }, { threshold: 0.08 });
  document.querySelectorAll(".scroll-reveal").forEach((el) => obs.observe(el));

  applyTheme();
})();
