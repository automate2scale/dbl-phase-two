const { seg, eo, eio, lerp, TextFx } = kit;
kit.scene('still-standing', {
  init(kit) {
    const fallen = [[260, 70], [520, 80], [760, 66], [980, 90]].map(([x, w], i) => '<g transform="translate(' + x + ' 930) rotate(' + (86 + i % 2 * 3) + ')">' + W.domino('ss-f' + i, w, w * 2.1, i === 0) + '</g>').join('');
    kit.stage.append(kit.h('<div class="ground"><div class="air"></div><div class="ss-cam" style="position:absolute;inset:0">' +
      '<svg class="art" viewBox="0 0 1920 1080">' + W.shop(kit, 21, 930) +
      '<ellipse class="ss-pool" cx="1420" cy="934" rx="300" ry="50" style="fill:color-mix(in srgb, var(--glow) 34%, transparent)"/>' +
      '<g class="ss-big" transform="translate(1530 930)">' + W.domino('ss-bd', 230, 480, true) + '</g>' + fallen + '</svg></div>' +
      '<div class="beam" style="left:1160px;width:540px"></div><div class="edge"></div><div class="calm" style="height:60%"></div>' +
      '<div class="words" style="left:110px;top:130px;width:900px"><h2 class="line ss-a">Those dominoes are down.</h2><h2 class="line ss-b" style="color:var(--glow)">But the biggest one is still standing.</h2></div></div>'));
    const q = (s) => kit.stage.querySelector(s);
    this.cam = new kit.Camera(q('.ss-cam'));
    this.cam.set([{ t: 0, cx: 960, cy: 560, z: 1.0 }, { t: 5, cx: 1180, cy: 640, z: 1.18, ease: eio }]);
    Object.assign(this, { a: q('.ss-a'), b: q('.ss-b'), pool: q('.ss-pool'), big: q('.ss-big') });
  },
  render(t) {
    this.cam.apply(t);
    TextFx.fadeFromRight(this.a, t, -0.4);
    TextFx.fadeFromRight(this.b, t, 1.2);
    this.pool.style.opacity = 0.7 + 0.3 * Math.sin(t * 1.6);
    this.big.setAttribute('transform', 'translate(1530 930) rotate(' + (0.6 * Math.sin(t * 1.1)).toFixed(2) + ')');
  },
});
