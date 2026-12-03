const { seg, eo, eio, eob, lerp, TextFx } = kit;
Object.assign(W, {
  // A super single wheel: wide tire, machined rim, lug ring. Centre at (0,0), so a scene spins it.
  wheel(cls, r) {
    let lugs = ''; for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5; lugs += '<circle cx="' + (Math.cos(a) * r * 0.3).toFixed(1) + '" cy="' + (Math.sin(a) * r * 0.3).toFixed(1) + '" r="' + (r * 0.04) + '" style="fill:var(--steel-lo)"/>'; }
    return '<g class="' + cls + '"><circle r="' + r + '" style="fill:var(--tire)"/><circle r="' + (r * 0.93) + '" style="fill:none;stroke:var(--night);stroke-width:' + (r * 0.05) + ';stroke-dasharray:' + (r * 0.12) + ' ' + (r * 0.08) + '"/>' +
      '<circle r="' + (r * 0.62) + '" style="fill:var(--steel-hi)"/><circle r="' + (r * 0.5) + '" style="fill:var(--steel)"/><path d="M' + (-r * 0.5) + ' 0 A' + (r * 0.5) + ' ' + (r * 0.5) + ' 0 0 1 ' + (r * 0.5) + ' 0" style="fill:var(--steel-hi);opacity:.5"/>' + lugs + '<circle r="' + (r * 0.14) + '" style="fill:var(--steel-lo)"/></g>';
  },
  // A severe-duty pickup on super singles, side view facing right. Ground contact at (0,0). Wheels in their own groups.
  truck(cls, paint) {
    const p = paint || 'var(--paint)', R = 104;
    return '<g class="' + cls + '"><ellipse cx="0" cy="4" rx="520" ry="22" style="fill:rgba(0,0,0,.45)"/>' +
      '<rect x="-470" y="-150" width="900" height="34" style="fill:var(--night)"/>' +
      '<path d="M-480 -300 H40 V-150 H-480 Z" style="fill:' + p + '"/><path d="M-480 -300 H40 V-286 H-480 Z" style="fill:color-mix(in srgb, ' + p + ' 60%, var(--second))"/>' +
      '<path d="M-460 -270 H-200 V-176 H-460 Z M-180 -270 H20 V-176 H-180 Z" style="fill:color-mix(in srgb, ' + p + ' 80%, var(--night))"/>' +
      '<path d="M50 -150 V-410 Q50 -430 72 -430 H232 Q258 -430 272 -404 L320 -300 H470 Q500 -300 506 -270 L516 -186 Q518 -150 490 -150 Z" style="fill:' + p + '"/>' +
      '<path d="M88 -400 H222 Q236 -400 244 -384 L288 -300 H88 Z" style="fill:color-mix(in srgb, var(--night) 70%, var(--main))"/><path d="M200 -396 L240 -310" style="stroke:color-mix(in srgb, var(--second) 40%, transparent);stroke-width:10"/>' +
      '<path d="M320 -300 H470 Q500 -300 506 -270" style="fill:none;stroke:color-mix(in srgb, ' + p + ' 55%, var(--second));stroke-width:8"/>' +
      '<rect x="488" y="-250" width="30" height="60" rx="6" style="fill:var(--steel-hi)"/><rect x="500" y="-178" width="46" height="40" rx="6" style="fill:var(--steel)"/>' +
      '<rect x="150" y="-260" width="40" height="10" rx="4" style="fill:var(--steel-hi)"/>' +
      '<path class="' + cls + '-flareR" d="M-390 -150 A140 140 0 0 1 -110 -150 H-90 A160 160 0 0 0 -410 -150 Z" style="fill:var(--night)"/>' +
      '<path class="' + cls + '-flareF" d="M230 -150 A140 140 0 0 1 510 -150 H530 A160 160 0 0 0 210 -150 Z" style="fill:var(--night)"/>' +
      '<g class="' + cls + '-rw" transform="translate(-250 ' + (-R) + ')">' + W.wheel(cls + '-rwi', R) + '</g>' +
      '<g class="' + cls + '-fw" transform="translate(370 ' + (-R) + ')">' + W.wheel(cls + '-fwi', R) + '</g></g>';
  },
});
kit.scene('what-fits', {
  init(kit) {
    kit.stage.append(kit.h('<div class="ground"><div class="air"></div><div class="wf-cam" style="position:absolute;inset:0">' +
      '<svg class="art" viewBox="0 0 1920 1080">' + W.shop(kit, 31, 860) +
      '<ellipse cx="1150" cy="864" rx="640" ry="70" style="fill:color-mix(in srgb, var(--glow) 22%, transparent)"/>' +
      '<g class="wf-truck" transform="translate(1150 860)">' + W.truck('wf-t') + '</g></svg>' +
      '<div class="tag wf-q1" style="left:1040px;top:250px;font-size:44px;padding:18px 30px;border-radius:22px">Will this fit my truck?</div>' +
      '<div class="tag wf-q2" style="left:1180px;top:370px;font-size:44px;padding:18px 30px;border-radius:22px;background:var(--main);border-color:var(--main)">What’s it gonna cost?</div></div>' +
      '<div class="beam" style="left:900px"></div><div class="edge"></div><div class="calm" style="height:48%"></div>' +
      '<div class="words" style="left:110px;bottom:90px;width:1000px"><p class="kicker wf-k">The domino still standing</p><h2 class="line wf-l" style="font-size:76px">About half the people who call us are still deciding what to buy.</h2></div></div>'));
    const q = (s) => kit.stage.querySelector(s);
    this.cam = new kit.Camera(q('.wf-cam'));
    this.cam.set([{ t: 0, cx: 1060, cy: 560, z: 1.0 }, { t: 11, cx: 1120, cy: 520, z: 1.12, ease: eio }]);
    Object.assign(this, { q1: q('.wf-q1'), q2: q('.wf-q2'), k: q('.wf-k'), l: q('.wf-l'), fw: q('.wf-t-fwi'), rw: q('.wf-t-rwi'), truck: q('.wf-truck') });
  },
  render(t) {
    this.cam.apply(t);
    this.truck.setAttribute('transform', 'translate(1150 ' + (860 - 2 * Math.sin(t * 1.3)).toFixed(2) + ')');
    [[this.q1, 5.4], [this.q2, 6.6]].forEach(([el, at]) => { const p = seg(t, at, at + 0.5); el.style.opacity = eo(p); el.style.transform = 'translateY(' + (lerp(30, 0, eo(p)) + 3 * Math.sin(t * 1.7 + at)) + 'px) scale(' + lerp(0.85, 1, eob(p, 1.7)) + ')'; });
    this.k.style.opacity = eo(seg(t, 0, 0.5));
    TextFx.fadeFromRight(this.l, t, 0.3);
  },
});
