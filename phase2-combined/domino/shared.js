// The DBL shop at night. Scenes stage these drawings; none redraws one.
window.W = {
  // Back wall of steel panels, a roll-up door, overhead light bars and a polished floor.
  shop(kit, seed, floorY) {
    const r = kit.rng(seed), fy = floorY || 760;
    let s = '<g class="shop"><rect width="1920" height="' + fy + '" style="fill:var(--wall)"/>';
    for (let x = 0; x < 1920; x += 160) s += '<rect x="' + (x + 4) + '" y="0" width="152" height="' + fy + '" style="fill:color-mix(in srgb, var(--panel) ' + Math.round(40 + r() * 40) + '%, var(--wall))"/><path d="M' + (x + 4) + ' 0V' + fy + '" style="stroke:var(--night);stroke-width:6"/>';
    s += '<g class="shop-door"><rect x="1180" y="' + (fy - 470) + '" width="560" height="470" style="fill:var(--steel-lo)"/>';
    for (let y = fy - 460; y < fy; y += 34) s += '<path d="M1180 ' + y + 'H1740" style="stroke:var(--night);stroke-width:3;opacity:.6"/>';
    s += '<rect x="1166" y="' + (fy - 486) + '" width="588" height="20" style="fill:var(--steel)"/></g>';
    s += '<g class="shop-lights">' + [260, 760, 1260, 1760].map(x => '<rect x="' + (x - 130) + '" y="40" width="260" height="16" rx="8" style="fill:var(--second)"/><rect x="' + (x - 140) + '" y="30" width="280" height="8" style="fill:var(--steel)"/>').join('') + '</g>';
    s += '<defs><linearGradient id="shop-floor-g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--panel)"/><stop offset="1" style="stop-color:var(--night)"/></linearGradient></defs>';
    s += '<rect y="' + fy + '" width="1920" height="' + (1080 - fy + 400) + '" fill="url(#shop-floor-g)"/><rect y="' + fy + '" width="1920" height="8" style="fill:var(--steel)"/>';
    for (let i = -8; i <= 8; i++) s += '<path d="M' + (960 + i * 120) + ' ' + fy + ' L' + (960 + i * 420) + ' 1480" style="stroke:var(--night);stroke-width:3;opacity:.5"/>';
    return s + '</g>';
  },
  // A machined steel domino. Pivot (0,0) is its bottom-right corner, so rotating the group topples it to the right.
  domino(cls, w, h, lit) {
    const id = cls + '-m';
    return '<g class="' + cls + '"><defs><linearGradient id="' + id + '" x1="0" y1="0" x2="1" y2="0"><stop offset="0" style="stop-color:var(--steel-hi)"/><stop offset=".55" style="stop-color:var(--steel)"/><stop offset="1" style="stop-color:var(--steel-lo)"/></linearGradient></defs>' +
      '<rect x="' + (-w) + '" y="' + (-h) + '" width="' + w + '" height="' + h + '" rx="' + (w * 0.08) + '" fill="url(#' + id + ')"/>' +
      '<rect x="' + (-w * 0.12) + '" y="' + (-h) + '" width="' + (w * 0.12) + '" height="' + h + '" style="fill:var(--steel-lo)"/>' +
      '<path d="M' + (-w * 0.88) + ' ' + (-h * 0.5) + 'H' + (-w * 0.12) + '" style="stroke:var(--night);stroke-width:' + Math.max(2, w * 0.04) + '"/>' +
      '<rect x="' + (-w) + '" y="' + (-h) + '" width="' + (w * 0.06) + '" height="' + h + '" style="fill:' + (lit ? 'var(--glow)' : 'var(--steel-hi)') + '"/>' +
      [0.25, 0.75].map(f => '<circle cx="' + (-w * 0.5) + '" cy="' + (-h * f) + '" r="' + (w * 0.11) + '" style="fill:var(--night)"/>').join('') + '</g>';
  },
  // A line of dominoes, each a scale bigger than the last. Topple times are pure functions of t.
  chain(kit, cls, x0, y, n, w0, grow, gap) {
    const list = []; let x = x0, w = w0;
    for (let i = 0; i < n; i++) { const h = w * 2.1; list.push({ x: x + w, w, h }); x += w + gap * w / w0; w *= grow; }
    return {
      list,
      markup: '<g class="' + cls + '">' + list.map((d, i) => '<g class="' + cls + '-d' + i + '" transform="translate(' + d.x + ' ' + y + ')">' + W.domino(cls + '-p' + i, d.w, d.h, i === 0) + '</g>').join('') + '</g>',
      bind(root) { list.forEach((d, i) => { d.el = root.querySelector('.' + cls + '-d' + i); }); },
      // start: when the first falls; step: delay to the next; rest: lean angle when it lands on the next one.
      render(t, start, step) {
        list.forEach((d, i) => {
          const t0 = start + i * step * Math.pow(1.08, i), next = list[i + 1];
          const rest = next ? Math.min(80, Math.asin(Math.min(1, (next.x - next.w - d.x) / d.h)) * 180 / Math.PI + 6) : 88;
          const p = kit.clamp01((t - t0) / (0.55 + i * 0.04));
          const a = rest * (p * p);
          d.el.setAttribute('transform', 'translate(' + d.x + ' ' + y + ') rotate(' + a.toFixed(2) + ')');
        });
      },
    };
  },
  // Daniel's desk: a phone with a call light, a monitor glow, a mug. Feet at (0,0).
  desk(cls) {
    return '<g class="' + cls + '"><rect x="-260" y="-150" width="520" height="26" rx="6" style="fill:var(--steel)"/><rect x="-240" y="-124" width="24" height="124" style="fill:var(--steel-lo)"/><rect x="216" y="-124" width="24" height="124" style="fill:var(--steel-lo)"/>' +
      '<rect x="-40" y="-330" width="250" height="160" rx="10" style="fill:var(--night);stroke:var(--steel);stroke-width:8"/><rect x="-28" y="-318" width="226" height="136" style="fill:color-mix(in srgb, var(--main) 50%, var(--night))"/><rect x="70" y="-170" width="30" height="20" style="fill:var(--steel)"/>' +
      '<g class="' + cls + '-phone"><rect x="-220" y="-190" width="130" height="40" rx="10" style="fill:var(--steel-lo)"/><path d="M-214 -194 q0 -30 30 -30 h70 q30 0 30 30 z" style="fill:var(--steel-hi)"/><circle class="' + cls + '-lamp" cx="-110" cy="-172" r="8" style="fill:var(--glow)"/></g>' +
      '<rect x="-70" y="-186" width="28" height="36" rx="4" style="fill:var(--accent)"/></g>';
  },
  // Rings around the phone: each from its own phase, so any frame comes from t alone.
  rings(cls, x, y) { return '<g class="' + cls + '" transform="translate(' + x + ' ' + y + ')">' + [0, 1, 2].map(() => '<circle r="40" style="fill:none;stroke:var(--glow);stroke-width:5"/>').join('') + '</g>'; },
  ringsRender(g, t, on) { [...g.children].forEach((c, i) => { const q = ((t * 1.2 + i / 3) % 1); c.setAttribute('r', (30 + q * 120).toFixed(1)); c.style.opacity = on * (1 - q) * 0.8; }); },
};
