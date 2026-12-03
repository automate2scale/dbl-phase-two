const { seg, eo, eio, eob, lerp, TextFx } = kit;
const PT_NODES = [['Shipping', 300], ['Truck Updates', 540], ['Support', 780]];
kit.scene('phone-tree', {
  init(kit) {
    const bz = (y) => ({ x0: 1060, y0: 540, cx: 1330, cy: y, x1: 1560, y1: y });
    this.paths = PT_NODES.map(n => bz(n[1]));
    const r = kit.rng(4);
    this.dots = Array.from({ length: 18 }, (_, i) => ({ b: i % 3, at: r() * 2.2 }));
    kit.stage.append(kit.h('<div class="ground"><div class="air"></div><div class="pt-cam" style="position:absolute;inset:0">' +
      '<svg class="art" viewBox="0 0 1920 1080">' + W.shop(kit, 9, 960) +
      '<g class="pt-lines">' + this.paths.map((p, i) => '<path class="pt-l' + i + '" d="M' + p.x0 + ' ' + p.y0 + ' Q' + p.cx + ' ' + p.cy + ' ' + p.x1 + ' ' + p.y1 + '" pathLength="1" style="fill:none;stroke:var(--glow);stroke-width:8;stroke-linecap:round;stroke-dasharray:1 1"/>').join('') + '</g>' +
      '<g class="pt-dots">' + this.dots.map(() => '<circle r="11" style="fill:var(--second)"/>').join('') + '</g>' +
      '<circle cx="1060" cy="540" r="96" style="fill:color-mix(in srgb, var(--main) 35%, transparent)"/><g class="pt-root" transform="translate(1060 540) scale(2.2)">' + W.handset('pt-hs') + '</g>' +
      PT_NODES.map((n, i) => '<circle class="pt-n' + i + '" cx="1580" cy="' + n[1] + '" r="26" style="fill:var(--main);stroke:var(--second);stroke-width:5"/>').join('') + '</svg>' +
      PT_NODES.map((n, i) => '<div class="tag pt-t' + i + '" style="left:1630px;top:' + (n[1] - 34) + 'px;font-size:40px">' + n[0] + '</div>').join('') + '</div>' +
      '<div class="edge"></div><div class="calm" style="width:62%;height:100%"></div>' +
      '<div class="words" style="left:110px;top:150px;width:820px"><p class="kicker pt-k">Phase I · The phone tree</p><h2 class="line pt-l">So we built a phone tree.</h2></div>' +
      '<div class="words" style="left:110px;bottom:130px;width:820px"><p class="big pt-n">50</p><p class="sub pt-s" style="font-size:44px">calls a week now skip Daniel and ring the right person on the team.</p></div></div>'));
    const q = (s) => kit.stage.querySelector(s);
    this.cam = new kit.Camera(q('.pt-cam'));
    this.cam.set([{ t: 0, cx: 1180, cy: 540, z: 1.08 }, { t: 10, cx: 1260, cy: 540, z: 1.16, ease: eio }]);
    this.lines = [0, 1, 2].map(i => q('.pt-l' + i));
    this.nodes = [0, 1, 2].map(i => q('.pt-n' + i));
    this.tags = [0, 1, 2].map(i => q('.pt-t' + i));
    this.dotEls = [...q('.pt-dots').children];
    Object.assign(this, { root: q('.pt-root'), k: q('.pt-k'), l: q('.pt-l'), n: q('.pt-n'), s: q('.pt-s'), num: q('.words .pt-n') });
  },
  render(t) {
    this.cam.apply(t);
    this.root.setAttribute('transform', 'translate(1060 540) scale(' + (2.2 * (1 + 0.04 * Math.sin(t * 5))).toFixed(3) + ')');
    this.lines.forEach((el, i) => { el.style.strokeDashoffset = 1 - eio(seg(t, 1.2 + i * 0.3, 2.4 + i * 0.3)); });
    this.nodes.forEach((el, i) => { const p = seg(t, 2.2 + i * 0.3, 2.8 + i * 0.3); el.setAttribute('r', (26 * eob(p, 1.8)).toFixed(1)); });
    this.tags.forEach((el, i) => { const p = eo(seg(t, 2.4 + i * 0.3, 2.9 + i * 0.3)); el.style.opacity = p; el.style.transform = 'translateX(' + lerp(30, 0, p) + 'px)'; });
    this.dotEls.forEach((el, i) => {
      const d = this.dots[i], P = this.paths[d.b], q = ((t - 3 - d.at) / 1.6);
      const u = ((q % 1) + 1) % 1, on = t > 3 + d.at ? 1 : 0;
      const x = (1 - u) * (1 - u) * P.x0 + 2 * (1 - u) * u * P.cx + u * u * P.x1, y = (1 - u) * (1 - u) * P.y0 + 2 * (1 - u) * u * P.cy + u * u * P.y1;
      el.setAttribute('cx', x.toFixed(1)); el.setAttribute('cy', y.toFixed(1)); el.style.opacity = on * Math.sin(Math.PI * u);
    });
    this.k.style.opacity = eo(seg(t, 0, 0.5));
    TextFx.fadeFromRight(this.l, t, 0.3);
    const big = this.n.parentElement ? kit.stage.querySelector('.big.pt-n') : this.n;
    big.style.opacity = eo(seg(t, 3, 3.5));
    kit.count(big, t, 3, 5.2);
    TextFx.fadeFromRight(this.s, t, 3.6);
  },
});
