// Portfolio interactions. Vanilla JS, no dependencies.
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Nav border on scroll + mobile menu
  const nav = $(".nav");
  const onScroll = () => nav && nav.classList.toggle("scrolled", scrollY > 8);
  addEventListener("scroll", onScroll, { passive: true }); onScroll();
  const menuBtn = $(".menu-btn"), links = $(".nav-links");
  menuBtn && menuBtn.addEventListener("click", () => {
    const open = links.classList.toggle("open");
    menuBtn.setAttribute("aria-expanded", open);
  });
  $$(".nav-links a").forEach(a => a.addEventListener("click", () => links.classList.remove("open")));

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

  // Reveal + count-up + flow animation
  const countUp = el => {
    const end = +el.dataset.count, suf = el.dataset.suffix || "";
    if (reduce) { el.textContent = end + suf; return; }
    const t0 = performance.now(), dur = 1400;
    const step = t => {
      const p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 3);
      el.textContent = Math.round(end * e) + suf;
      if (p < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };
  const ro = "IntersectionObserver" in window ? new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    const el = e.target;
    el.classList.add("in");
    if (el.dataset.count) countUp(el);
    if (el.classList.contains("flow")) $$(".node", el).forEach((n, i) => n.style.animationDelay = i * 90 + "ms");
    ro.unobserve(el);
  }), { threshold: 0.15 }) : null;
  $$(".reveal, [data-count], .flow").forEach(el => ro ? ro.observe(el) : el.classList.add("in"));

  // Typed role line
  const typed = $(".typed");
  if (typed) {
    const words = JSON.parse(typed.dataset.words || "[]");
    if (reduce || !words.length) { typed.textContent = words[0] || ""; }
    else {
      let wi = 0, ci = 0, del = false;
      const tick = () => {
        const w = words[wi];
        typed.textContent = w.slice(0, ci);
        if (!del && ci < w.length) ci++;
        else if (!del) { del = true; return setTimeout(tick, 1600); }
        else if (ci > 0) ci--;
        else { del = false; wi = (wi + 1) % words.length; }
        setTimeout(tick, del ? 28 : 55);
      };
      tick();
    }
  }

  // Neural-network canvas in hero
  const cv = $("#net");
  if (cv && !reduce) {
    const ctx = cv.getContext("2d");
    let W, H, pts = [], mouse = { x: -999, y: -999 }, raf, visible = true;
    const DPR = Math.min(2, devicePixelRatio || 1);
    const size = () => {
      const r = cv.getBoundingClientRect();
      W = r.width; H = r.height; cv.width = W * DPR; cv.height = H * DPR; ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
      const n = Math.round(Math.min(90, (W * H) / 14000));
      pts = Array.from({ length: n }, () => ({ x: Math.random() * W, y: Math.random() * H, vx: (Math.random() - .5) * .25, vy: (Math.random() - .5) * .25 }));
    };
    const draw = () => {
      ctx.clearRect(0, 0, W, H);
      for (const p of pts) {
        p.x += p.vx; p.y += p.vy;
        if (p.x < 0 || p.x > W) p.vx *= -1;
        if (p.y < 0 || p.y > H) p.vy *= -1;
        const dx = p.x - mouse.x, dy = p.y - mouse.y, d = Math.hypot(dx, dy);
        if (d < 120) { p.x += dx / d * .6; p.y += dy / d * .6; }
      }
      for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++) {
        const a = pts[i], b = pts[j], d = Math.hypot(a.x - b.x, a.y - b.y);
        if (d < 130) { ctx.strokeStyle = `rgba(167,139,250,${(1 - d / 130) * .35})`; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke(); }
      }
      for (const p of pts) { ctx.fillStyle = "rgba(94,234,212,.75)"; ctx.beginPath(); ctx.arc(p.x, p.y, 1.6, 0, 7); ctx.fill(); }
      if (visible) raf = requestAnimationFrame(draw);
    };
    size(); draw();
    addEventListener("resize", () => { cancelAnimationFrame(raf); size(); draw(); });
    cv.parentElement.addEventListener("pointermove", e => { const r = cv.getBoundingClientRect(); mouse.x = e.clientX - r.left; mouse.y = e.clientY - r.top; });
    cv.parentElement.addEventListener("pointerleave", () => { mouse.x = mouse.y = -999; });
    new IntersectionObserver(([e]) => { visible = e.isIntersecting; if (visible) { cancelAnimationFrame(raf); draw(); } }).observe(cv);
  }

  // Project filters
  const filters = $$(".filter");
  filters.forEach(b => b.addEventListener("click", () => {
    filters.forEach(x => x.setAttribute("aria-pressed", x === b));
    const c = b.dataset.cat;
    $$(".pcard").forEach(card => card.classList.toggle("hide", c !== "all" && card.dataset.cat !== c));
  }));

  // Hover-to-play demo videos
  $$("video[data-hover]").forEach(v => {
    const host = v.closest(".tile") || v;
    host.addEventListener("mouseenter", () => v.play().catch(() => {}));
    host.addEventListener("mouseleave", () => v.pause());
  });

  // Copy email
  $$("[data-copy]").forEach(b => b.addEventListener("click", async e => {
    e.preventDefault();
    try { await navigator.clipboard.writeText(b.dataset.copy); } catch { location.href = "mailto:" + b.dataset.copy; return; }
    const lab = $(".lab", b) || b, old = lab.textContent;
    lab.textContent = "Copied to clipboard"; b.classList.add("copy-ok");
    setTimeout(() => { lab.textContent = old; b.classList.remove("copy-ok"); }, 1800);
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
    const close = () => { pal.classList.remove("open"); back.classList.remove("open"); };
    $$("[data-cmdk]").forEach(b => b.addEventListener("click", open));
    back.addEventListener("click", close);
    input.addEventListener("input", () => { sel = 0; render(); });
    addEventListener("keydown", e => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") { e.preventDefault(); pal.classList.contains("open") ? close() : open(); return; }
      if (e.key === "/" && !pal.classList.contains("open") && !/input|textarea/i.test(document.activeElement.tagName)) { e.preventDefault(); open(); return; }
      if (!pal.classList.contains("open")) return;
      if (e.key === "Escape") close();
      else if (e.key === "ArrowDown") { e.preventDefault(); sel = Math.min(sel + 1, shown.length - 1); render(); }
      else if (e.key === "ArrowUp") { e.preventDefault(); sel = Math.max(sel - 1, 0); render(); }
      else if (e.key === "Enter") { const a = $(".sel a", list); if (a) { close(); a.click(); } }
    });
  }
})();
