const { seg, eo, eio, eob, lerp, TextFx } = kit;
const GH_COLS = ['New estimate', 'Call booked', 'Accepted', 'Paid'];
kit.scene('in-ghl', {
  init(kit) {
    const cols = GH_COLS.map((c, i) => '<div style="position:absolute;left:' + (120 + i * 430) + 'px;top:440px;width:400px;height:520px;border-radius:16px;background:color-mix(in srgb, var(--night) 70%, var(--panel))"><p style="margin:18px 22px;font-size:28px;font-weight:700;color:var(--accent)">' + c + '</p></div>').join('');
    const ghost = [1, 2, 3].map(i => '<div style="position:absolute;left:' + (140 + i * 430) + 'px;top:510px;width:360px;height:120px;border-radius:12px;background:color-mix(in srgb, var(--accent) 14%, transparent)"></div>').join('');
    kit.stage.append(kit.h('<div class="ground"><div class="air"></div><div class="gh-cam" style="position:absolute;inset:0">' +
      '<div class="card" style="left:90px;top:360px;width:1740px;height:640px"></div><div style="position:absolute;left:130px;top:384px;font-size:28px;font-weight:700;letter-spacing:.14em;color:var(--glow)">GOHIGHLEVEL · SALES PIPELINE</div>' + cols + ghost +
      '<div class="gh-card" style="position:absolute;left:140px;top:510px;width:360px;padding:18px 22px;border-radius:12px;background:var(--main);box-shadow:0 20px 50px rgba(0,0,0,.45)"><p style="margin:0;font-size:30px;font-weight:800">Ford F-550 build</p><p style="margin:6px 0 0;font-size:26px">6 parts · $18,400 example</p></div>' +
      '<div class="card gh-note" style="left:1180px;top:150px;width:640px;padding:22px 28px;display:flex;gap:20px;align-items:center"><svg width="56" height="56" viewBox="0 0 56 56"><circle cx="28" cy="28" r="28" style="fill:var(--main)"/><path d="M28 14 q-10 0 -10 12 v8 l-4 4 h28 l-4 -4 v-8 q0 -12 -10 -12 z M24 42 h8 q0 4 -4 4 q-4 0 -4 -4 z" style="fill:var(--second)"/></svg><div><p style="margin:0;font-size:28px;font-weight:800">To Daniel: new build request</p><p style="margin:4px 0 0;font-size:26px;color:var(--accent)">Name · Ford F-550 · $18,400</p></div></div></div>' +
      '<div class="edge"></div>' +
      '<div class="words" style="left:110px;top:90px;width:1000px"><h2 class="line gh-a" style="font-size:70px">The build lands in our system on its own.</h2><p class="sub gh-s">Daniel walks in knowing the truck, the parts and the number.</p></div></div>'));
    const q = (s) => kit.stage.querySelector(s);
    this.cam = new kit.Camera(q('.gh-cam'));
    this.cam.set([{ t: 0, cx: 960, cy: 560, z: 1.0 }, { t: 9, cx: 960, cy: 580, z: 1.04, ease: eio }]);
    Object.assign(this, { card: q('.gh-card'), note: q('.gh-note'), a: q('.gh-a'), s: q('.gh-s') });
  },
  render(t) {
    this.cam.apply(t);
    const d = seg(t, 1.0, 1.8), dy = lerp(-420, 0, eob(d, 1.5));
    this.card.style.opacity = d > 0 ? 1 : 0;
    this.card.style.transform = 'translateY(' + dy.toFixed(1) + 'px) rotate(' + lerp(-6, 0, eo(d)).toFixed(2) + 'deg) scale(' + (1 + 0.02 * Math.sin(t * 2)).toFixed(3) + ')';
    const n = seg(t, 2.4, 3.0);
    this.note.style.opacity = eo(n);
    this.note.style.transform = 'translateX(' + lerp(80, 0, eob(n, 1.5)) + 'px)';
    TextFx.fadeFromRight(this.a, t, -0.4);
    TextFx.fadeFromRight(this.s, t, 3.2);
  },
});
