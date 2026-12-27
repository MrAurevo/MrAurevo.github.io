// Header animation: code scrolling on the left and in the glasses of the picture, rain, a lightning strike now and then, and, once per visit to the page,
// the name glitches and the tagline is typed again.
// On by default for everyone, on purpose; the button in the header turns it off and the choice is kept.
// Nothing runs while the header is off screen.
{
  const hero = document.querySelector(".hero");
  let on = true, stop = null;
  try { const saved = localStorage.getItem("motion"); if (saved) on = saved === "on"; } catch (_) {}

  // The code on the left, coloured like in an editor. It stays, still, when the animation is off.
  const SOURCE = `def think(human, ai):
    idea = human.ask()
    code = ai.build(idea)
    while not works(code):
        code = ai.fix(code)
    return human.test(code)

git commit -m "it works"

model = load("local")
app = think(me, ai)
app.ship(free=True)

# no account, no telemetry
def install(app):
    app.open()
    return app.use()

for bug in human.find(app):
    app = ai.fix(bug)
    human.test(app)

git commit -m "fixed it"

if human.happy(app):
    release(app, price=0)
else:
    app = think(me, ai)

git push
`;
  const KIND = { k: /^(def|while|not|return|for|in|if|else)$/, g: /^(git|True|0)$/, h: /^(human|me)$/, a: /^ai$/,
    f: /^(think|ask|build|works|fix|test|load|ship|commit|push|install|open|use|find|happy|release)$/ };
  const code = document.createElement("pre"), roll = document.createElement("div");
  code.className = "code";
  code.setAttribute("aria-hidden", "true");
  for (const part of (SOURCE + "\n" + SOURCE + "\n").split(/(#.*|"[^"]*"|\w+)/)) {
    const kind = part[0] === "#" ? "c" : part[0] === '"' ? "s" : Object.keys(KIND).find((k) => KIND[k].test(part));
    if (!kind) { roll.append(part); continue; }
    const piece = document.createElement("span");
    piece.className = kind; piece.textContent = part; roll.append(piece);
  }
  code.append(roll);
  hero.querySelector("picture").after(code);

  const button = document.createElement("button");
  button.className = "motion";
  button.type = "button";
  button.innerHTML = "Animation<i></i>";
  hero.append(button);
  const apply = () => {
    button.setAttribute("aria-pressed", on);
    if (on) stop = start();
    else if (stop) { stop(); stop = null; }
  };
  button.addEventListener("click", () => {
    on = !on;
    try { localStorage.setItem("motion", on ? "on" : "off"); } catch (_) {}
    apply();
  });
  apply();

  function start() {
    const city = hero.querySelector(".city");
    const canvas = document.createElement("canvas");
    canvas.className = "storm";
    canvas.setAttribute("aria-hidden", "true");
    city.closest("picture").after(canvas);
    const g = canvas.getContext("2d");
    const rnd = (a, b) => a + Math.random() * (b - a);

    // Top of the skyline in img/city.webp: [end of the step, height], both as a share of the picture.
    const ROOFS = [[.02, .32], [.06, .38], [.1, .47], [.13, .41], [.21, .49], [.33, .5], [.384, .48], [.42, .54], [.6, .54],
      [.66, .51], [.72, .5], [.75, .42], [.795, .44], [.83, .37], [.86, .4], [.925, .44], [.965, .32], [1, .39]];
    const WATER = .705, WIDE = [2560, 1060], PHONE = [900, 1060], PHONE_LEFT = 830;

    let w = 0, h = 0, map, drops = [];
    function size() {
      const dpr = Math.min(devicePixelRatio || 1, 1.5);
      w = hero.clientWidth; h = hero.clientHeight;
      canvas.width = w * dpr; canvas.height = h * dpr;
      g.setTransform(dpr, 0, 0, dpr, 0, 0);
      // Same crop as .city: object-fit cover, object-position 50% 62%.
      const phone = matchMedia("(max-width:700px)").matches, [iw, ih] = phone ? PHONE : WIDE;
      const s = Math.max(w / iw, h / ih), left = (w - iw * s) / 2 - (phone ? PHONE_LEFT * s : 0), top = (h - ih * s) * .62;
      map = { x: (f) => left + f * WIDE[0] * s, y: (f) => top + f * ih * s, share: (x) => (x - left) / (WIDE[0] * s) };
      const n = Math.round(Math.min(150, w * h / 7500));
      drops = Array.from({ length: n }, () => {
        const near = Math.random();
        return { x: rnd(0, w * 1.2), y: rnd(-h, h), len: 9 + near * 17, v: 420 + near * 520, tone: Math.floor(near * 3) };
      });
    }
    const roof = (x) => map.y(ROOFS.find(([end]) => map.share(x) <= end)?.[1] ?? .4);

    function rain(dt) {
      g.lineWidth = 1;
      for (let tone = 0; tone < 3; tone++) {
        g.strokeStyle = `rgba(205,205,220,${.16 + tone * .11})`;
        g.beginPath();
        for (const d of drops) {
          if (d.tone !== tone) continue;
          d.y += d.v * dt; d.x -= d.v * dt * .2;
          if (d.y > h) { d.y = -d.len - rnd(0, 60); d.x = rnd(0, w * 1.2); }
          g.moveTo(d.x, d.y); g.lineTo(d.x + d.len * .2, d.y - d.len);
        }
        g.stroke();
      }
    }

    let bolt = null, next = 0;
    function strike(now) {
      // On the sides, away from the name on wide screens (the canvas is behind it anyway).
      const side = Math.random() < .5 ? rnd(.05, .2) : rnd(.8, .95), x0 = w * side;
      const lines = [];
      const grow = (x, y, end, main) => {
        const pts = [[x, y]];
        while (y < end) {
          x += rnd(-13, 13); y += rnd(7, 17); pts.push([x, y]);
          if (main && Math.random() < .14) grow(x, y, Math.min(end, y + rnd(35, 90)), false);
        }
        lines.push({ pts, main });
      };
      grow(x0, -5, roof(x0) + 30, true);
      bolt = { x: x0, lines, t: now };
      next = now + rnd(9000, 17000);
    }
    // One strike: a quick rise, a small dip, a slow fade. Never a strobe.
    const glow = (ms) => ms < 60 ? ms / 60 : ms < 130 ? 1 - (ms - 60) / 175 : ms < 190 ? .6 + (ms - 130) / 240 : .85 * Math.exp(-(ms - 190) / 170);

    function lightning(now) {
      if (now > next) strike(now);
      if (!bolt) return;
      const ms = now - bolt.t, a = glow(ms);
      if (ms > 1100) { bolt = null; return; }
      g.save();
      g.beginPath(); g.moveTo(map.x(0), -10);
      let from = 0;
      for (const [end, top] of ROOFS) { g.lineTo(map.x(from), map.y(top)); g.lineTo(map.x(end), map.y(top)); from = end; }
      g.lineTo(map.x(1), -10); g.closePath(); g.clip();
      const r = Math.max(w * .42, 320), sky = g.createRadialGradient(bolt.x, h * .2, 0, bolt.x, h * .2, r);
      sky.addColorStop(0, `rgba(255,170,175,${.42 * a})`); sky.addColorStop(1, `rgba(190,60,65,${.05 * a})`);
      g.fillStyle = sky; g.fillRect(0, 0, w, h);
      g.lineJoin = "round";
      for (const [width, alpha, color] of [[14, .1, "255,120,120"], [6, .22, "255,170,170"], [2, 1, "255,240,240"]]) {
        for (const { pts, main } of bolt.lines) {
          g.lineWidth = main ? width : width * .5;
          g.strokeStyle = `rgba(${color},${alpha * a * (main ? 1 : .6)})`;
          g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.stroke();
        }
      }
      g.restore();
      const wy = map.y(WATER), lake = g.createRadialGradient(bolt.x, wy, 0, bolt.x, wy, w * .16);
      lake.addColorStop(0, `rgba(255,170,175,${.2 * a})`); lake.addColorStop(1, "rgba(255,120,120,0)");
      g.fillStyle = lake; g.fillRect(0, wy, w, h - wy);
    }

    let frame = 0, last = 0;
    function draw(now) {
      frame = requestAnimationFrame(draw);
      const dt = Math.min(.05, (now - last) / 1000); last = now;
      g.clearRect(0, 0, w, h);
      rain(dt); lightning(now);
    }
    size();
    const faces = document.querySelectorAll(".life");
    for (const face of faces) face.classList.add("run");
    const resized = new ResizeObserver(size), seen = new IntersectionObserver(([e]) => {
      cancelAnimationFrame(frame);
      code.classList.toggle("run", e.isIntersecting);
      if (e.isIntersecting) { last = performance.now(); next = Math.max(next, last + 2500); frame = requestAnimationFrame(draw); }
    });
    resized.observe(hero); seen.observe(hero);

    // Opening: strike, glitch, then the tagline is typed again.
    const name = hero.querySelector("h1");
    let endTyping = null, wait = setTimeout(() => {
      if (scrollY > h / 2) return;
      strike(performance.now());
      wait = setTimeout(() => {
        name.classList.add("glitch");
        name.addEventListener("animationend", (e) => { if (e.target === name.firstElementChild && !e.pseudoElement) name.classList.remove("glitch"); });
        endTyping = type();
      }, 260);
    }, 1100);

    return () => {
      clearTimeout(wait); cancelAnimationFrame(frame);
      resized.disconnect(); seen.disconnect(); canvas.remove(); code.classList.remove("run"); for (const face of faces) face.classList.remove("run");
      name.classList.remove("glitch");
      if (endTyping) endTyping();
    };
  }

  // The text stays whole in the page (screen readers, copy, layout): only its colour hides what is not typed yet.
  function type() {
    if (!window.Highlight || !CSS.highlights) return null;
    const lede = hero.querySelector(".lede"), lang = document.documentElement.lang;
    const text = lede.querySelector(`[lang=${lang}]`).firstChild, rest = new Range();
    const cursor = document.createElement("i");
    cursor.className = "cursor"; cursor.setAttribute("aria-hidden", "true");
    lede.append(cursor);
    CSS.highlights.set("untyped", new Highlight(rest));
    let frame = 0;
    const end = () => { cancelAnimationFrame(frame); CSS.highlights.delete("untyped"); cursor.remove(); };
    const begin = performance.now() + 450;
    const step = (now) => {
      const n = Math.max(0, Math.floor((now - begin) / 30));
      if (n >= text.length || document.documentElement.lang !== lang) return end();
      rest.setStart(text, n); rest.setEnd(text, text.length);
      const next = new Range(); next.setStart(text, n); next.setEnd(text, n + 1);
      const box = next.getBoundingClientRect(), base = lede.getBoundingClientRect();
      if (box.height) cursor.style.transform = `translate(${box.left - base.left}px,${box.top - base.top}px)`;
      frame = requestAnimationFrame(step);
    };
    step(performance.now());
    return end;
  }
}
