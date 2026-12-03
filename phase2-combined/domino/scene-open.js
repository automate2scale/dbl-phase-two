const { seg, eo, eio, lerp, TextFx } = kit;
kit.scene('open', {
  init(kit) {
    this.chain = W.chain(kit, 'open-ch', 150, 860, 8, 22, 1.42, 20);
    kit.stage.append(kit.h('<div class="ground"><div class="air"></div><div class="open-cam" style="position:absolute;inset:0">' +
      '<svg class="art" viewBox="0 0 1920 1080">' + W.shop(kit, 3, 860) +
      '<ellipse class="open-spot" cx="200" cy="862" rx="260" ry="40" style="fill:color-mix(in srgb, var(--glow) 30%, transparent)"/>' + this.chain.markup + '</svg></div>' +
      '<div class="beam" style="left:-40px"></div><div class="beam" style="left:1300px;opacity:.6"></div><div class="edge"></div>' +
      '<div class="words open-a" style="left:110px;top:110px;width:1100px"><p class="kicker">DBL Design · Phase II</p><h1 class="line" style="font-size:150px">The first domino</h1></div>' +
      '<div class="words open-b" style="left:110px;top:120px;width:1250px"><h2 class="line">One small domino can knock over one half again its size.</h2></div>' +
      '<div class="words open-c" style="left:110px;top:120px;width:1300px"><h2 class="line">Line enough of them up, and one tap brings down something enormous.</h2></div></div>'));
    const q = (s) => kit.stage.querySelector(s);
    this.chain.bind(kit.stage);
    this.cam = new kit.Camera(q('.open-cam'));
    this.cam.set([{ t: 0, cx: 420, cy: 700, z: 2.1 }, { t: 3.6, cx: 470, cy: 690, z: 1.95, ease: eio }, { t: 10.5, cx: 960, cy: 560, z: 1, ease: eio }, { t: 12, cx: 960, cy: 555, z: 0.99 }]);
    Object.assign(this, { a: q('.open-a'), b: q('.open-b'), c: q('.open-c'), aL: q('.open-a .line'), bL: q('.open-b .line'), cL: q('.open-c .line'), spot: q('.open-spot') });
  },
  render(t) {
    this.cam.apply(t);
    this.chain.render(t, 4.2, 0.55);
    this.spot.style.opacity = 0.6 + 0.3 * Math.sin(t * 1.4);
    this.a.style.opacity = 1 - eo(seg(t, 3.1, 3.6));
    this.a.style.transform = 'translateY(' + (-2 * t) + 'px)';
    TextFx.fadeFromRight(this.aL, t, -0.5);
    this.b.style.opacity = t < 7.4 ? 1 : 1 - eo(seg(t, 7.4, 7.9));
    TextFx.fadeFromRight(this.bL, t, 3.7);
    this.c.style.opacity = t < 7.8 ? 0 : 1;
    TextFx.fadeFromRight(this.cL, t, 7.9);
  },
});
