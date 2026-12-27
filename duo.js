// Ada and Alan: they look around quietly, and play their 35-second scene when asked. The sound loads only then.
{
  const { creer: create, EXPR: FACES, melange: blend } = DUO_DRAW;
  const box = document.querySelector(".duet"), sound = new Audio(), button = box.querySelector(".hear");
  const caption = box.querySelector(".caption"), bar = box.querySelector(".bar i");
  sound.preload = "none";
  const clamp = (x) => Math.min(1, Math.max(0, x)), level = (s, x) => {
    const i = Math.floor(x), a = parseInt(s[i] || "0", 36), b = parseInt(s[i + 1] || "0", 36);
    return (a + (b - a) * (x - i)) / 35;
  };
  const cast = ["ada", "alan"].map((id) => {
    const c = create(id), place = box.querySelector("." + id);
    place.prepend(c.svg);
    return { id, ...c, place, now: { ...FACES[id].ecoute }, talk: 0, blink: 1 + Math.random() * 3, snow: 0, power: 1, jump: 0, speed: 0 };
  });

  // state: "rest" (never played or finished), "play", "pause"
  let state = "rest", scene = null, shown = -1, frame = 0, last = 0, clock = 0, base = 0, seen = false, met = false, broken = -9, after = -1;
  const lang = () => (document.documentElement.lang === "fr" ? "fr" : "en");
  const moving = () => { const b = document.querySelector(".motion"); return !b || b.getAttribute("aria-pressed") === "true"; };

  function set(next) {
    state = next;
    box.dataset.state = next;
    if (next === "play") wake();
  }

  function say(n) {
    if (n === shown) return;
    shown = n;
    caption.replaceChildren();
    if (n < 0) return;
    const line = scene.lines[n], name = document.createElement("b");
    name.textContent = line.who === "ada" ? "Ada" : "Alan";
    caption.className = "caption " + line.who;
    caption.append(name);
    for (const [, text] of line.parts) {
      const s = document.createElement("span");
      s.textContent = text + " ";
      caption.append(s);
    }
    const who = cast.find((c) => c.id === line.who);
    if (moving()) who.speed = line.face === "excite" ? 190 : 90;
  }

  function draw(ms) {
    frame = 0;
    const dt = Math.min(.05, (ms - last) / 1000 || 0); last = ms; clock += dt;
    const lively = moving();
    let t = -1, n = -1;
    if (state === "play") {
      // The player gives its time in steps: glide between them, and follow it when it drifts.
      base += dt;
      if (Math.abs(base - sound.currentTime) > .08 || sound.paused) base = sound.currentTime;
      else base += (sound.currentTime - base) * .1;
    }
    if (state !== "rest") {
      t = base;
      scene.lines.forEach((l, i) => { if (t >= l.parts[0][0] - .04) n = i; });
      say(n);
      if (n >= 0) scene.lines[n].parts.forEach(([at], i) => caption.children[i + 1].classList.toggle("on", t >= at - .04));
      bar.style.transform = `scaleX(${clamp(t / scene.length)})`;
    }
    const line = n >= 0 ? scene.lines[n] : null;
    for (const c of cast) {
      const talking = line && line.who === c.id && t <= line.end + .05 && state === "play";
      let face = "ecoute";
      if (line) face = line.who === c.id ? line.face : line.other;
      if (after >= 0) face = c.id === "ada" ? "taquin" : "vexe";
      // Alan loses his picture on Ada's best lines, from the middle of the line on.
      if (face === "casse") {
        const hit = line.parts[0][0] + (line.end - line.parts[0][0]) * .6;
        if (t >= hit && broken < hit - .5) broken = t;
        face = "surpris";
      }
      const hurt = c.id === "alan" && broken >= 0 ? t - broken : 9;
      c.snow = hurt < .9 ? 1 - clamp((hurt - .55) / .35) : 0;
      const k = 1 - Math.exp(-dt * 13);
      c.now = blend(c.now, FACES[c.id][face], k);
      c.talk += ((talking ? 1 : 0) - c.talk) * (1 - Math.exp(-dt * 22));
      const voice = talking ? level(scene.open, t * 30) : 0, width = talking ? level(scene.wide, t * 30) : .5;
      c.blink -= dt;
      if (c.blink < -.16) c.blink = 1.8 + Math.random() * 3.4;
      const blink = lively && c.blink < 0 ? Math.sin(clamp(-c.blink / .16) * Math.PI) : 0;
      c.power = Math.min(1, c.power + dt / .9);
      c.speed -= (c.jump * 260 + c.speed * 11) * dt;
      c.jump += c.speed * dt;
      const e = { ...c.now }, sway = lively ? 1 : 0, phase = c.id === "ada" ? 0 : 2;
      e.w *= 1 + (width - .5) * .36 * c.talk;
      if (state === "rest" && after < 0) e.px += sway * Math.sin(clock * .7 + phase) * 4;
      c.dessine({ ...e, a: voice, parle: c.talk, cil: blink, neige: c.snow, n: Math.floor(clock * 18), allume: c.power, saut: Math.max(0, c.jump), ant: c.jump * .5 + sway * Math.sin(clock * 1.3 + phase) * 1.5,
        dec: c.snow * Math.sin(clock * 60) * 5, t: lively ? clock : 0 });
      const beat = voice * c.talk * sway;
      c.svg.style.transform = `translateY(${(sway * Math.sin(clock * 1.7 + phase) * 1.2 - beat * 5).toFixed(2)}px) rotate(${(sway * Math.sin(clock * .9 + phase) * .7 + beat * (c.id === "ada" ? 1.2 : -1.2)).toFixed(2)}deg)`;
      c.place.classList.toggle("quiet", !!line && state === "play" && line.who !== c.id);
    }
    if (after >= 0 && (after -= dt) < 0) after = -1;
    if (seen && (lively || state === "play" || after >= 0)) wake();
  }
  function wake() { if (!frame) { frame = requestAnimationFrame(draw); } }

  function stop() {
    sound.pause(); base = 0; broken = -9; say(-1); bar.style.transform = "scaleX(0)"; set("rest"); wake();
  }
  button.addEventListener("click", async () => {
    if (state === "play") { sound.pause(); set("pause"); wake(); return; }
    if (state === "rest") {
      scene = DUO_SCENES[lang()]; broken = -9; after = -1; base = 0;
      const src = new URL(box.dataset[lang()] || scene.audio, document.baseURI).href;
      if (sound.src !== src) sound.src = src; else sound.currentTime = 0;
    }
    box.classList.remove("failed");
    set("play");
    try { await sound.play(); } catch (err) { if (err.name !== "AbortError") { stop(); box.classList.add("failed"); } }
  });
  // At the end, Alan's picture goes off, then comes back.
  sound.addEventListener("ended", () => { stop(); after = 2.6; cast[1].power = 0; wake(); });
  sound.addEventListener("pause", () => { if (state === "play" && !sound.ended) { set("pause"); wake(); } });
  // The scene follows the language of the page.
  new MutationObserver(() => { if (state !== "rest" && scene !== DUO_SCENES[lang()]) stop(); }).observe(document.documentElement, { attributeFilter: ["lang"] });
  document.addEventListener("click", (e) => { if (e.target.closest(".motion")) wake(); });

  new IntersectionObserver(([e]) => {
    seen = e.isIntersecting;
    if (seen && !met && moving()) { met = true; for (const c of cast) c.power = c.id === "ada" ? 0 : -.35; }
    if (seen) wake();
  }, { threshold: .15 }).observe(box);
  draw(0);
}
