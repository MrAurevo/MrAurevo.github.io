// The page for wrong addresses: Ada looks at Alan, and Alan loses his picture now and then.
{
  const { creer: create, EXPR: FACES } = DUO_DRAW;
  const calm = matchMedia("(prefers-reduced-motion:reduce)").matches;
  const cast = [["ada", "blase"], ["alan", "triste"]].map(([id, face]) => {
    const c = create(id);
    document.querySelector("." + id).prepend(c.svg);
    return { id, ...c, face: FACES[id][face] || FACES[id].ecoute, phase: id === "ada" ? 0 : 2 };
  });
  const draw = (ms) => {
    const t = calm ? 0 : ms / 1000, burst = t % 5;
    for (const c of cast) {
      const blink = (t + c.phase * .9) % 3.7, snow = c.id === "alan" && burst > 3.6 && burst < 4.4 ? 1 : 0;
      c.dessine({ ...c.face, a: 0, parle: 0, cil: !calm && blink < .16 ? Math.sin(blink / .16 * Math.PI) : 0, neige: snow, n: Math.floor(t * 18),
        allume: 1, saut: 0, ant: Math.sin(t * 1.3 + c.phase) * 1.5, dec: snow * Math.sin(t * 60) * 5, t });
      c.svg.style.transform = `rotate(${(Math.sin(t * .9 + c.phase) * .7).toFixed(2)}deg)`;
    }
    if (!calm) requestAnimationFrame(draw);
  };
  draw(0);
}
