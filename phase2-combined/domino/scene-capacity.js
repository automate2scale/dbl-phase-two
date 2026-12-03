const { seg, eo, eio, eob, lerp, TextFx } = kit;
kit.scene('capacity', {
  init(kit) {
    const chip = (cls, a, b) => '<div class="cap-chip ' + cls + '" style="display:flex;flex-direction:column;align-items:center;gap:4px"><span style="font-family:var(--display, var(--sans, system-ui, sans-serif));font-size:110px;font-weight:900;line-height:1;font-variant-numeric:tabular-nums">' + a + '</span><span style="font-size:30px;font-weight:600;color:var(--accent)">' + b + '</span></div>';
    const op = (cls, s) => '<div class="cap-op ' + cls + '" style="font-size:90px;font-weight:300;color:var(--glow)">' + s + '</div>';
    kit.stage.append(kit.h('<div class="ground"><div class="air"></div><div class="cap-cam" style="position:absolute;inset:0">' +
      '<svg class="art" viewBox="0 0 1920 1080">' + W.shop(kit, 14, 980) + '<g opacity=".35" transform="translate(1650 980) scale(1.2)">' + W.desk('cap-desk') + '</g></svg></div>' +
      '<div class="cap-sweep" style="position:absolute;left:0;top:300px;width:1920px;height:520px;background:radial-gradient(50% 50% at 50% 50%, color-mix(in srgb, var(--main) 45%, transparent), transparent)"></div><div class="edge"></div>' +
      '<div class="words" style="left:110px;top:90px;width:1700px"><p class="kicker cap-k">What that gives back</p></div>' +
      '<div class="cap-row1" style="position:absolute;left:0;right:0;top:220px;display:flex;justify-content:center;align-items:center;gap:56px">' + chip('cap-c1', '50', 'calls a week') + op('cap-o1', '+') + chip('cap-c2', '10', 'self-booked calls') + op('cap-o2', '=') + chip('cap-c3', '60', 'a week') + '</div>' +
      '<div class="cap-row2" style="position:absolute;left:0;right:0;top:470px;display:flex;justify-content:center;align-items:center;gap:56px">' + op('cap-o3', '×') + chip('cap-c4', '20 min', 'of phone and email tag each') + op('cap-o4', '=') + chip('cap-c5', '20 hrs', 'a week') + '</div>' +
      '<div class="words cap-end" style="left:0;right:0;top:300px;align-items:center;text-align:center"><p class="big cap-n" style="font-size:260px;color:var(--second)">$10,000</p><p class="sub cap-s" style="font-size:46px;width:1300px">a week of Daniel’s capacity, back in the business.</p><p class="cap-f" style="font-size:30px;color:var(--accent)">At a conservative $500 an hour</p></div></div>'));
    const q = (s) => kit.stage.querySelector(s);
    this.cam = new kit.Camera(q('.cap-cam'));
    this.cam.set([{ t: 0, cx: 960, cy: 540, z: 1.02 }, { t: 11, cx: 980, cy: 540, z: 1.08, ease: eio }]);
    this.seq = [['.cap-c1', 0.2], ['.cap-o1', 0.9], ['.cap-c2', 1.2], ['.cap-o2', 2.0], ['.cap-c3', 2.3], ['.cap-o3', 3.6], ['.cap-c4', 3.9], ['.cap-o4', 4.8], ['.cap-c5', 5.1]].map(([s, at]) => ({ el: q(s), at }));
    Object.assign(this, { r1: q('.cap-row1'), r2: q('.cap-row2'), end: q('.cap-end'), n: q('.cap-n'), s: q('.cap-s'), f: q('.cap-f'), k: q('.cap-k'), sw: q('.cap-sweep') });
  },
  render(t) {
    this.cam.apply(t);
    this.seq.forEach(({ el, at }) => { const p = seg(t, at, at + 0.45); el.style.opacity = eo(p); el.style.transform = 'translateY(' + lerp(30, 0, eo(p)) + 'px) scale(' + lerp(0.9, 1, eob(p, 1.6)) + ')'; });
    const out = eio(seg(t, 6.6, 7.2));
    this.r1.style.opacity = this.r2.style.opacity = 1 - out;
    this.r1.style.transform = 'translateY(' + (-60 * out) + 'px)'; this.r2.style.transform = 'translateY(' + (-60 * out) + 'px)';
    this.k.style.opacity = eo(seg(t, 0, 0.4)) * (1 - out);
    const inn = seg(t, 7.0, 7.7);
    this.end.style.opacity = eo(inn);
    this.end.style.transform = 'scale(' + lerp(0.92, 1, eob(inn, 1.5)) + ')';
    kit.count(this.n, t, 7.0, 8.6);
    this.s.style.opacity = eo(seg(t, 7.8, 8.3));
    this.f.style.opacity = eo(seg(t, 8.6, 9.1));
    this.sw.style.opacity = 0.4 + 0.6 * eo(inn) * (0.85 + 0.15 * Math.sin(t * 1.5));
  },
});
