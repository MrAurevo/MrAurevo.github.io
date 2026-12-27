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

  // Contact form. Without this script the browser posts it itself.
  const form = document.querySelector(".contact");
  if (form) form.addEventListener("submit", async (ev) => {
    ev.preventDefault();
    const button = form.querySelector(".btn"), state = form.querySelector(".state");
    const say = (en, fr, bad) => {
      state.innerHTML = `<span lang="en">${en}</span><span lang="fr">${fr}</span>`;
      state.classList.toggle("bad", !!bad);
    };
    button.disabled = true;
    say("Sending…", "Envoi…");
    try {
      const r = await fetch(form.action, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" }, signal: AbortSignal.timeout(20000) });
      if (!r.ok || !(await r.json()).success) throw new Error(r.status);
      form.reset();
      say("Message sent. Thank you!", "Message envoyé. Merci !");
    } catch (_) {
      say("Not sent. Your text is still here: try again, or write to me on Discord.", "Pas envoyé. Ton texte est toujours là : réessaie, ou écris-moi sur Discord.", true);
    }
    button.disabled = false;
  });

  // Total number of visits: stays hidden if the counter does not answer (ad blocker, setting off).
  const visits = document.querySelector("[data-visits]");
  if (visits) fetch(visits.dataset.visits).then((r) => (r.ok ? r.json() : Promise.reject())).then(({ count }) => {
    visits.querySelector("b").textContent = count;
    visits.hidden = false;
  }).catch(() => {});
}
