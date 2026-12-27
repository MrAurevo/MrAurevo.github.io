{
  const all = (s) => document.querySelectorAll(s);
  const root = document.documentElement;

  const setLang = (l) => {
    root.lang = l;
    all("[data-lang]").forEach((b) => b.setAttribute("aria-pressed", b.dataset.lang === l));
  };
  setLang(root.lang);
  all("[data-lang]").forEach((b) => b.addEventListener("click", () => {
    setLang(b.dataset.lang);
    try { localStorage.setItem("lang", b.dataset.lang); } catch (_) {}
  }));

  all("[data-filter]").forEach((b) => b.addEventListener("click", () => {
    all("[data-filter]").forEach((x) => x.setAttribute("aria-pressed", x === b));
    all("#list article").forEach((a) => { a.hidden = b.dataset.filter !== "" && a.dataset.cat !== b.dataset.filter; });
  }));

  const zoom = document.getElementById("zoom");
  all("[data-shot]").forEach((b) => b.addEventListener("click", () => {
    const from = b.querySelector("img"), to = zoom.querySelector("img");
    to.src = from.src; to.alt = from.alt;
    zoom.showModal();
  }));
  zoom.addEventListener("click", (ev) => { if (ev.target === zoom) zoom.close(); });

  // Demo videos play while they are on screen, unless the visitor paused them, wants less motion or saves data.
  const calm = matchMedia("(prefers-reduced-motion:reduce)").matches || (navigator.connection && navigator.connection.saveData);
  if (!calm) {
    const seen = new IntersectionObserver((entries) => entries.forEach(({ target: v, isIntersecting }) => {
      if (isIntersecting) { if (!v.dataset.stopped) v.play().catch(() => {}); }
      else if (!v.paused) { v.dataset.auto = "1"; v.pause(); }
    }), { threshold: 0.4 });
    all("video.clip").forEach((v) => {
      v.addEventListener("pause", () => { if (!v.dataset.auto) v.dataset.stopped = "1"; delete v.dataset.auto; });
      v.addEventListener("play", () => { delete v.dataset.stopped; });
      seen.observe(v);
    });
  }

  all("[data-copy]").forEach((b) => b.addEventListener("click", async () => {
    const before = b.innerHTML;
    try { await navigator.clipboard.writeText(b.dataset.copy); b.textContent = "OK"; }
    catch (_) { b.textContent = "Ctrl+C"; getSelection().selectAllChildren(b.parentNode.querySelector("code")); }
    setTimeout(() => { b.innerHTML = before; }, 1500);
  }));
}
