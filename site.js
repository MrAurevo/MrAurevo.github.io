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

  // The email address, put back together here to slow down spam robots.
  all("[data-domain]").forEach((a) => {
    const mail = a.dataset.name + "@" + a.dataset.domain, copy = a.nextElementSibling;
    a.textContent = mail; a.href = "mailto:" + mail;
    copy.dataset.copy = mail; copy.hidden = false;
  });

  all("[data-copy]").forEach((b) => b.addEventListener("click", async () => {
    const before = b.innerHTML;
    try { await navigator.clipboard.writeText(b.dataset.copy); b.textContent = "OK"; }
    catch (_) { b.textContent = "Ctrl+C"; getSelection().selectAllChildren(b.previousElementSibling); }
    setTimeout(() => { b.innerHTML = before; }, 1500);
  }));

  // Total number of visits: stays hidden if the number does not come.
  const visits = document.querySelector("[data-visits]");
  if (visits) fetch(visits.dataset.visits).then((r) => (r.ok ? r.json() : Promise.reject())).then(({ count }) => {
    if (!Number.isInteger(count)) return;
    visits.querySelector("b").textContent = String(count).replace(/\B(?=(\d{3})+$)/g, "\u202f");
    visits.classList.toggle("single", count === 1);
    visits.hidden = false;
  }).catch(() => {});
}
