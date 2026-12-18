// Portfolio interactions. Vanilla JS, no dependencies.
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];


  // Nav border on scroll + mobile menu
  const nav = $(".nav");
  const onScroll = () => nav && nav.classList.toggle("scrolled", scrollY > 8);
  addEventListener("scroll", onScroll, { passive: true }); onScroll();
  const menuBtn = $(".menu-btn"), links = $(".nav-links");
  menuBtn && menuBtn.addEventListener("click", () => {
    const open = links.classList.toggle("open");
    menuBtn.setAttribute("aria-expanded", open);
  });
  $$(".nav-links a").forEach(a => a.addEventListener("click", () => {
    links.classList.remove("open");
    menuBtn?.setAttribute("aria-expanded", "false");
  }));

  // Active section in nav
  const secs = $$("main section[id]");
  if (secs.length && "IntersectionObserver" in window) {
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) $$(".nav-links a").forEach(a => a.classList.toggle("active", a.getAttribute("href") === "#" + e.target.id));
    }), { rootMargin: "-45% 0px -50% 0px" });
    secs.forEach(s => io.observe(s));
  }

  // Cursor spotlight on tiles
  document.addEventListener("pointermove", e => {
    const t = e.target.closest && e.target.closest(".tile");
    if (!t) return;
    const r = t.getBoundingClientRect();
    t.style.setProperty("--mx", e.clientX - r.left + "px");
    t.style.setProperty("--my", e.clientY - r.top + "px");
  }, { passive: true });

  // Static results from the November export, with the two verified totals.
  const scopes = $$("[data-scope]");
  scopes.forEach(b => b.addEventListener("click", () => {
    const filtered = b.dataset.scope === "id";
    scopes.forEach(s => s.setAttribute("aria-pressed", String(s === b)));
    $(".experiment").classList.toggle("filtered", filtered);
    $("#amount").textContent = filtered ? "£1,132,407.74" : "£1,461,756.25";
    $("#meaning").textContent = filtered
      ? "65,584 lines remain. The filter leaves out £329,348.51, or 22.53% of net sales."
      : "84,445 eligible lines. The amber segment covers sales without a customer ID.";
  }));
  function showLibrary() {
    if (location.hash === "#projects" && $(".library")) $(".library").open = true;
  }
  showLibrary();
  addEventListener("hashchange", showLibrary);
  $$('a[href="#projects"]').forEach(link => link.addEventListener("click", () => {
    if ($(".library")) $(".library").open = true;
  }));
  addEventListener("keydown", e => {
    if (e.key === "Escape" && links?.classList.contains("open")) {
      links.classList.remove("open");
      menuBtn.setAttribute("aria-expanded", "false");
      menuBtn.focus();
    }
  });

  // Project filters
  const filters = $$(".filter");
  filters.forEach(b => b.addEventListener("click", () => {
    filters.forEach(x => x.setAttribute("aria-pressed", x === b));
    const c = b.dataset.cat;
    $$(".pcard").forEach(card => card.classList.toggle("hide", c !== "all" && card.dataset.cat !== c));
  }));

  // Command palette (Cmd/Ctrl + K)
  const idxEl = $("#search-index");
  const pal = $(".cmdk"), back = $(".cmdk-back");
  if (idxEl && pal) {
    const items = JSON.parse(idxEl.textContent);
    const input = $("input", pal), list = $("ul", pal);
    let sel = 0, shown = [];
    const score = (it, q) => {
      if (!q) return 1;
      const hay = (it.t + " " + it.d + " " + it.k).toLowerCase();
      let s = 0;
      for (const w of q.toLowerCase().split(/\s+/).filter(Boolean)) {
        if (it.t.toLowerCase().includes(w)) s += 3; else if (hay.includes(w)) s += 1; else return 0;
      }
      return s;
    };
    const render = () => {
      const q = input.value.trim();
      shown = items.map(it => [score(it, q), it]).filter(x => x[0] > 0).sort((a, b) => b[0] - a[0]).slice(0, 12).map(x => x[1]);
      sel = Math.min(sel, Math.max(0, shown.length - 1));
      list.innerHTML = shown.length ? shown.map((it, i) =>
        `<li class="${i === sel ? "sel" : ""}" role="option" aria-selected="${i === sel}"><a href="${it.u}"${it.x ? ' target="_blank" rel="noopener"' : ""}><span><span class="t">${it.t}</span><br><small>${it.d}</small></span><span class="k">${it.k}</span></a></li>`
      ).join("") : `<li class="empty">No match. Try "RAG", "eval", "AWS" or "YOLO".</li>`;
      const s = $(".sel", list); s && s.scrollIntoView({ block: "nearest" });
    };
    const open = () => { pal.classList.add("open"); back.classList.add("open"); input.value = ""; sel = 0; render(); setTimeout(() => input.focus(), 10); };
    const close = () => {
      pal.classList.remove("open");
      back.classList.remove("open");
      document.querySelector("[data-cmdk]")?.focus({ preventScroll: true });
    };
    $$("[data-cmdk]").forEach(b => b.addEventListener("click", open));
    back.addEventListener("click", close);
    list.addEventListener("click", e => { if (e.target.closest("a")) close(); });
    input.addEventListener("input", () => { sel = 0; render(); });
    addEventListener("keydown", e => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") { e.preventDefault(); pal.classList.contains("open") ? close() : open(); return; }
      if (e.key === "/" && !pal.classList.contains("open") && !/input|textarea/i.test(document.activeElement.tagName)) { e.preventDefault(); open(); return; }
      if (!pal.classList.contains("open")) return;
      if (e.key === "Escape") close();
      else if (e.key === "ArrowDown") { e.preventDefault(); sel = Math.min(sel + 1, shown.length - 1); render(); }
      else if (e.key === "ArrowUp") { e.preventDefault(); sel = Math.max(sel - 1, 0); render(); }
      else if (e.key === "Tab") {
        const controls = [input, ...$$("a", list)];
        const i = controls.indexOf(document.activeElement);
        if (e.shiftKey && i === 0) { e.preventDefault(); controls.at(-1).focus(); }
        else if (!e.shiftKey && i === controls.length - 1) { e.preventDefault(); input.focus(); }
      }
      else if (e.key === "Enter" && document.activeElement === input) { const a = $(".sel a", list); if (a) { close(); a.click(); } }
    });
  }
})();
