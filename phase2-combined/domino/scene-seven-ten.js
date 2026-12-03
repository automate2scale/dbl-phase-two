const { seg, eo, eio, eob, lerp, TextFx } = kit;
kit.scene('seven-ten', {
  init(kit) {
    this.icons = Array.from({ length: 10 }, (_, i) => ({ x: 1010 + (i % 5) * 150, y: 250 + Math.floor(i / 5) * 150, dan: i !== 2 && i !== 6 && i !== 9 }));
    kit.stage.append(kit.h('<div class="ground"><div class="air"></div><div class="st-cam" style="position:absolute;inset:0">' +
      '<svg class="art" viewBox="0 0 1920 1080">' + W.shop(kit, 41, 980) +
      '<ellipse cx="1310" cy="984" rx="420" ry="50" style="fill:color-mix(in srgb, var(--glow) 26%, transparent)"/>' +
      '<g transform="translate(1310 980) scale(1.25)">' + W.desk('st-desk') + '</g>' + W.rings('st-rings', 1180, 760) +
      this.icons.map((c, i) => '<g class="st-i' + i + '" transform="translate(' + c.x + ' ' + c.y + ')">' + W.handset('st-h' + i) + '</g>').join('') + '</svg>' +
      '<div class="tag st-dan" style="left:1310px;top:600px;transform:translateX(-50%);font-size:38px;background:var(--main);border-color:var(--main)">Daniel</div></div>' +
      '<div class="edge"></div><div class="calm" style="width:58%;height:100%"></div>' +
      '<div class="words" style="left:110px;top:140px;width:820px"><p class="big st-n" style="font-size:220px">7 of 10</p><h2 class="line st-l" style="font-size:64px">When someone picks up, the call ends with Daniel.</h2><p class="sub st-s">Often while he builds the estimate live on the phone.</p></div></div>'));
    const q = (s) => kit.stage.querySelector(s);
    this.cam = new kit.Camera(q('.st-cam'));
    this.cam.set([{ t: 0, cx: 1080, cy: 540, z: 1.04 }, { t: 9, cx: 1140, cy: 560, z: 1.12, ease: eio }]);
    this.icons.forEach((c, i) => { c.el = q('.st-i' + i); });
    Object.assign(this, { rings: q('.st-rings'), n: q('.st-n'), l: q('.st-l'), s: q('.st-s'), dan: q('.st-dan') });
  },
  render(t) {
    this.cam.apply(t);
    let landed = 0;
    this.icons.forEach((c, i) => {
      const show = eob(seg(t, 0.2 + i * 0.08, 0.6 + i * 0.08), 1.6);
      const go = eio(seg(t, 2.2 + i * 0.22, 3.2 + i * 0.22));
      if (go >= 1 && c.dan) landed++;
      const tx = c.dan ? 1200 : c.x, ty = c.dan ? 760 : c.y;
      const x = lerp(c.x, tx, go), y = lerp(c.y, ty, go) - (c.dan ? 120 * Math.sin(Math.PI * go) : 0);
      c.el.setAttribute('transform', 'translate(' + x.toFixed(1) + ' ' + y.toFixed(1) + ') scale(' + (show * (c.dan ? lerp(1, 0.4, go) : 1)).toFixed(3) + ')');
      c.el.style.opacity = c.dan ? 1 - 0.9 * seg(go, 0.85, 1) : 0.45 + 0.55 * (1 - go);
    });
    W.ringsRender(this.rings, t, landed > 0 ? 1 : 0);
    this.dan.style.transform = 'translateX(-50%) scale(' + (1 + 0.03 * landed).toFixed(3) + ')';
    this.n.style.opacity = eo(seg(t, 0.3, 0.8));
    TextFx.fadeFromRight(this.l, t, 1.0);
    TextFx.fadeFromRight(this.s, t, 4.4);
  },
});
