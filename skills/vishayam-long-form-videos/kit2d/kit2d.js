// kit2d.js — flat 2D / 2.5D explainer animation kit (Canvas 2D). Every frame is a pure function of t.
// Parallax camera, flat-shaded scenery, rigged actors (tiger, elephant, person, drone, jeep...), motion graphics.
export const E = {
  linear: x => x, in: x => x * x, out: x => 1 - (1 - x) * (1 - x), inOut: x => x < .5 ? 2 * x * x : 1 - Math.pow(-2 * x + 2, 2) / 2,
  back: x => { const c = 1.70158, c3 = c + 1; return 1 + c3 * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); },
  expo: x => x >= 1 ? 1 : 1 - Math.pow(2, -10 * x),
  elastic: x => x <= 0 ? 0 : x >= 1 ? 1 : Math.pow(2, -10 * x) * Math.sin((x * 10 - .75) * (2 * Math.PI / 3)) + 1,
  bounce: x => { const n1 = 7.5625, d1 = 2.75; if (x < 1 / d1) return n1 * x * x; if (x < 2 / d1) return n1 * (x -= 1.5 / d1) * x + .75; if (x < 2.5 / d1) return n1 * (x -= 2.25 / d1) * x + .9375; return n1 * (x -= 2.625 / d1) * x + .984375; },
};
export const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const prog = (t, a, b, e = E.inOut) => e(cl((t - a) / (b - a)));
export const lerp = (a, b, k) => a + (b - a) * k;
// key(t, [[t0, v0], [t1, v1, ease?], ...]) -> number or array
export function key(t, ks) {
  if (t <= ks[0][0]) return ks[0][1];
  for (let i = 1; i < ks.length; i++) if (t <= ks[i][0]) {
    const [a, va] = ks[i - 1], [b, vb, e] = ks[i]; const k = (e || E.inOut)(cl((t - a) / (b - a)));
    return Array.isArray(va) ? va.map((v, j) => lerp(v, vb[j], k)) : lerp(va, vb, k);
  }
  return ks[ks.length - 1][1];
}
export function rng(seed = 1) { let s = seed >>> 0 || 1; return () => (s = (s * 16807) % 2147483647, (s - 1) / 2147483646); }
const rgb = (c, a = 1) => Array.isArray(c) ? `rgba(${c[0]},${c[1]},${c[2]},${a})` : c;
const shade = (c, k) => c.map(v => Math.round(cl(v * k, 0, 255)));

// ---------------------------------------------------------------- stage + parallax camera
export function stage(canvas) {
  const ctx = canvas.getContext('2d'); const W = canvas.width, H = canvas.height;
  const cam = { x: 0, y: 0, zoom: 1, rot: 0, shake: 0 };
  // layer(depth, fn): depth 0 = infinitely far (no motion), 1 = ground plane, >1 = foreground
  function layer(d, fn) {
    ctx.save(); const z = 1 + (cam.zoom - 1) * d; ctx.translate(W / 2, H / 2); ctx.rotate(cam.rot * d); ctx.scale(z, z);
    ctx.translate(-W / 2 - cam.x * d + cam.shake * Math.sin(performance.now()) * 0, -H / 2 - cam.y * d); fn(ctx); ctx.restore();
  }
  return { canvas, ctx, W, H, cam, layer, clear: c => { ctx.fillStyle = c || '#000'; ctx.fillRect(0, 0, W, H); } };
}

// ---------------------------------------------------------------- moods
export const MOOD = {
  dawn: { sky: [[255, 196, 140], [255, 230, 190], [140, 175, 220]], sun: [255, 236, 190], hill: [[183, 140, 150], [139, 120, 140], [96, 110, 120]], leaf: [[48, 120, 66], [74, 156, 80], [160, 210, 110]], ground: [120, 150, 70], soil: [130, 95, 60], amb: [255, 200, 150, .10] },
  day: { sky: [[110, 185, 255], [175, 220, 255], [225, 242, 255]], sun: [255, 250, 225], hill: [[110, 170, 150], [80, 145, 110], [60, 120, 80]], leaf: [[40, 120, 60], [70, 165, 75], [165, 225, 115]], ground: [120, 175, 70], soil: [150, 110, 70], amb: [255, 255, 255, 0] },
  dusk: { sky: [[60, 50, 110], [230, 110, 90], [255, 190, 120]], sun: [255, 170, 100], hill: [[120, 70, 110], [90, 55, 95], [60, 45, 80]], leaf: [[40, 70, 60], [60, 100, 70], [140, 150, 100]], ground: [80, 95, 60], soil: [90, 70, 55], amb: [255, 120, 80, .12] },
  night: { sky: [[8, 14, 40], [20, 32, 72], [40, 60, 110]], sun: [225, 235, 255], hill: [[30, 45, 80], [24, 38, 66], [18, 30, 52]], leaf: [[16, 50, 46], [26, 78, 64], [70, 130, 120]], ground: [24, 52, 42], soil: [36, 34, 32], amb: [40, 60, 140, .18] },
  fog: { sky: [[205, 208, 205], [225, 226, 222], [240, 240, 236]], sun: [255, 248, 230], hill: [[190, 195, 190], [175, 182, 178], [160, 170, 165]], leaf: [[78, 112, 86], [100, 135, 105], [160, 190, 160]], ground: [140, 160, 120], soil: [150, 140, 120], amb: [230, 230, 230, .0] },
};

// ---------------------------------------------------------------- scenery
export function sky(c, W, H, m, t = 0, o = {}) {
  const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, rgb(m.sky[2])); g.addColorStop(.55, rgb(m.sky[1])); g.addColorStop(1, rgb(m.sky[0]));
  c.fillStyle = g; c.fillRect(-W, -H, W * 3, H * 3);
  const sx = o.sunX ?? W * .72, sy = o.sunY ?? H * .24;
  const rg = c.createRadialGradient(sx, sy, 0, sx, sy, H * .55); rg.addColorStop(0, rgb(m.sun, .55)); rg.addColorStop(1, rgb(m.sun, 0)); c.fillStyle = rg; c.fillRect(-W, -H, W * 3, H * 3);
  c.fillStyle = rgb(m.sun); c.beginPath(); c.arc(sx, sy, H * .055, 0, 7); c.fill();
  if (m === MOOD.night) { const r = rng(5); c.fillStyle = 'rgba(255,255,255,.8)'; for (let i = 0; i < 120; i++) { const x = r() * W * 1.6 - W * .3, y = r() * H * .5, s = r() * 1.6 + .4; c.globalAlpha = .4 + .6 * Math.abs(Math.sin(t * 2 + i)); c.fillRect(x, y, s, s); } c.globalAlpha = 1; }
  if (o.clouds !== false && m !== MOOD.night) { const r = rng(9); for (let i = 0; i < 5; i++) { const x = ((r() * W * 1.6 + t * (8 + r() * 10)) % (W * 1.8)) - W * .3, y = H * (.08 + r() * .22), s = 40 + r() * 60; cloud(c, x, y, s, m === MOOD.fog ? .5 : .9); } }
}
export function cloud(c, x, y, s, a = .9) { c.fillStyle = `rgba(255,255,255,${a})`; c.beginPath(); for (const [dx, dy, r] of [[0, 0, 1], [1.1, -.35, .8], [2, 0, .9], [.9, .25, .9], [-1, .1, .7]]) { c.moveTo(x + dx * s + r * s, y + dy * s); c.arc(x + dx * s, y + dy * s, r * s, 0, 7); } c.fill(); }
export function hills(c, W, y, amp, col, seed = 1, wav = 260) {
  const r = rng(seed); const ph = r() * 9, ph2 = r() * 9; c.fillStyle = rgb(col); c.beginPath(); c.moveTo(-W, y + 600);
  for (let x = -W; x <= W * 2; x += 20) c.lineTo(x, y - amp * (.6 * Math.sin(x / wav + ph) + .4 * Math.sin(x / (wav * .43) + ph2)));
  c.lineTo(W * 2, y + 600); c.closePath(); c.fill();
}
export function ground(c, W, H, y, m) {
  const g = c.createLinearGradient(0, y, 0, H); g.addColorStop(0, rgb(shade(m.ground, 1.05))); g.addColorStop(1, rgb(shade(m.ground, .78))); c.fillStyle = g; c.fillRect(-W, y, W * 3, H * 2);
}
export function path(c, pts, w, col) { c.strokeStyle = rgb(col); c.lineWidth = w; c.lineCap = 'round'; c.lineJoin = 'round'; c.beginPath(); pts.forEach((p, i) => i ? c.lineTo(...p) : c.moveTo(...p)); c.stroke(); }
// flat stylized tree: trunk + 3-tone canopy (shadow side, body, highlight)
export function tree(c, x, y, s, m, seed = 1, sway = 0) {
  const r = rng(seed); const [dk, md, hi] = m.leaf; const h = s * (1.6 + r() * .6);
  c.fillStyle = rgb([92, 62, 40]); c.beginPath(); c.moveTo(x - s * .09, y); c.lineTo(x - s * .05, y - h); c.lineTo(x + s * .05, y - h); c.lineTo(x + s * .1, y); c.fill();
  c.fillStyle = rgb([70, 46, 30]); c.beginPath(); c.moveTo(x + s * .01, y); c.lineTo(x + .0, y - h); c.lineTo(x + s * .05, y - h); c.lineTo(x + s * .1, y); c.fill();
  const cx = x + sway * s * .05, cy = y - h - s * .35; const blobs = [[0, 0, .62], [-.42, .18, .45], [.42, .16, .47], [-.18, -.3, .45], [.22, -.28, .42]];
  c.fillStyle = rgb(dk); c.beginPath(); for (const [dx, dy, rr] of blobs) { c.moveTo(cx + dx * s + rr * s, cy + dy * s + s * .06); c.arc(cx + dx * s, cy + dy * s + s * .06, rr * s, 0, 7); } c.fill();
  c.fillStyle = rgb(md); c.beginPath(); for (const [dx, dy, rr] of blobs) { c.moveTo(cx + dx * s - s * .05 + rr * s * .9, cy + dy * s - s * .03); c.arc(cx + dx * s - s * .05, cy + dy * s - s * .03, rr * s * .9, 0, 7); } c.fill();
  c.fillStyle = rgb(hi, .55); c.beginPath(); for (const [dx, dy, rr] of blobs.slice(3)) { c.moveTo(cx + dx * s - s * .12 + rr * s * .45, cy + dy * s - s * .14); c.arc(cx + dx * s - s * .12, cy + dy * s - s * .14, rr * s * .45, 0, 7); } c.fill();
}
export function bush(c, x, y, s, m, seed = 1) {
  const r = rng(seed); const [dk, md, hi] = m.leaf; const bl = []; for (let i = 0; i < 5; i++) bl.push([(i - 2) * .38 + (r() - .5) * .2, -.25 - r() * .25, .35 + r() * .2]);
  c.fillStyle = rgb(dk); c.beginPath(); for (const [dx, dy, rr] of bl) { c.moveTo(x + dx * s + rr * s, y + dy * s); c.arc(x + dx * s, y + dy * s, rr * s, 0, 7); } c.fill();
  c.fillStyle = rgb(md); c.beginPath(); for (const [dx, dy, rr] of bl) { c.moveTo(x + dx * s - s * .04 + rr * s * .82, y + dy * s - s * .05); c.arc(x + dx * s - s * .04, y + dy * s - s * .05, rr * s * .82, 0, 7); } c.fill();
  c.fillStyle = rgb(hi, .5); c.beginPath(); for (const [dx, dy, rr] of bl) { c.moveTo(x + dx * s - s * .1 + rr * s * .3, y + dy * s - s * .15); c.arc(x + dx * s - s * .1, y + dy * s - s * .15, rr * s * .3, 0, 7); } c.fill();
  c.fillStyle = rgb(dk); c.fillRect(x - s * 1.1, y - 2, s * 2.2, s * .12);
}
export function grass(c, x0, x1, y, m, seed = 3, t = 0, n = 120) {
  const r = rng(seed); for (let i = 0; i < n; i++) { const x = lerp(x0, x1, r()), h = 8 + r() * 18, w = Math.sin(t * 1.5 + x * .02) * 3; c.strokeStyle = rgb(m.leaf[r() < .5 ? 1 : 0]); c.lineWidth = 2; c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + w * .5, y - h * .6, x + w + (r() - .5) * 6, y - h); c.stroke(); }
}
export function forestBand(c, W, y, s, m, seed, count, t = 0) { const r = rng(seed); for (let i = 0; i < count; i++) tree(c, -W * .2 + i * (W * 1.4 / count) + r() * 30, y + r() * 14, s * (.85 + r() * .3), m, seed * 31 + i, Math.sin(t + i)); }
export function rays(c, W, H, x, a = .08) { c.save(); c.globalCompositeOperation = 'lighter'; for (let k = 0; k < 5; k++) { const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, `rgba(255,240,200,${a})`); g.addColorStop(1, 'rgba(255,240,200,0)'); c.fillStyle = g; const xx = x - 300 + k * 140; c.beginPath(); c.moveTo(xx, 0); c.lineTo(xx + 60, 0); c.lineTo(xx - 260, H); c.lineTo(xx - 380, H); c.fill(); } c.restore(); }
export function fogBand(c, W, y, h, a, t = 0) { for (let i = 0; i < 3; i++) { const g = c.createLinearGradient(0, y - h, 0, y + h); g.addColorStop(0, 'rgba(240,240,236,0)'); g.addColorStop(.5, `rgba(240,240,236,${a})`); g.addColorStop(1, 'rgba(240,240,236,0)'); c.fillStyle = g; c.fillRect(-W + Math.sin(t * .3 + i) * 80, y - h + i * h * .3, W * 3, h * 2); } }
export function vignette(c, W, H, a = .45) { const g = c.createRadialGradient(W / 2, H / 2, H * .35, W / 2, H / 2, H * .95); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,0,${a})`); c.fillStyle = g; c.fillRect(0, 0, W, H); }
export function tint(c, W, H, m) { if (m.amb[3] > 0) { c.fillStyle = rgb(m.amb.slice(0, 3), m.amb[3]); c.fillRect(0, 0, W, H); } }
export function shadow(c, x, y, w, a = .25) { c.fillStyle = `rgba(0,0,0,${a})`; c.beginPath(); c.ellipse(x, y, w, w * .18, 0, 0, 7); c.fill(); }

// ---------------------------------------------------------------- actors (side view; local origin at feet centre; s = body length px)
const OR = [236, 132, 36], OR_D = [204, 102, 22], CR = [252, 240, 222], BK = [30, 18, 12];
// tiger(c, x, y, s, {ph: walk phase (rad), gait: 0 stand..1 walk..2 run, face: 1|-1, lie: 0..1, look: head turn -1..1})
export function tiger(c, x, y, s, o = {}) {
  const ph = o.ph || 0, g = o.gait ?? 1, f = o.face || 1, lie = o.lie || 0, k = s / 300;
  c.save(); c.translate(x, y); c.scale(k * f, k); shadow(c, 0, 0, 150, .22);
  const bob = (g > 0 ? Math.sin(ph * 2) * 4 * Math.min(g, 1.5) : 0) + lie * 60, str = g > 1.5 ? .75 : .5;
  const leg = (lx, off, col, front) => {
    if (lie > .5) { c.fillStyle = rgb(col); c.beginPath(); c.ellipse(lx + (front ? 40 : 0), -12, 46, 13, 0, 0, 7); c.fill(); c.fillStyle = rgb(CR); c.beginPath(); c.ellipse(lx + (front ? 84 : 44), -10, 16, 10, 0, 0, 7); c.fill(); return; }
    const a = g ? Math.sin(ph + off) * str * Math.min(g, 1) : 0, kn = g ? Math.max(0, Math.sin(ph + off + 1.3)) * .7 * (front ? -1 : 1) : 0;
    const hx = lx, hy = -120 + bob, kx = hx + Math.sin(a) * 52, ky = hy + Math.cos(a) * 52, fx = kx + Math.sin(a + kn) * 50, fy = Math.min(-6, ky + Math.cos(a + kn) * 50);
    c.strokeStyle = rgb(col); c.lineCap = 'round'; c.lineWidth = 30; c.beginPath(); c.moveTo(hx, hy); c.lineTo(kx, ky); c.stroke(); c.lineWidth = 22; c.beginPath(); c.moveTo(kx, ky); c.lineTo(fx, fy); c.stroke();
    c.fillStyle = rgb(CR); c.beginPath(); c.ellipse(fx + 8, fy + 2, 20, 11, 0, 0, 7); c.fill();
  };
  leg(-75, Math.PI, OR_D, false); leg(90, 0, OR_D, true);
  // tail
  const tw = Math.sin(ph * 1.5) * 10; c.strokeStyle = rgb(OR); c.lineWidth = 14; c.lineCap = 'round'; c.beginPath(); c.moveTo(-125, -128 + bob); c.bezierCurveTo(-185, -110 + bob + tw, -200, -170 + bob, -175 - tw, -205 + bob); c.stroke();
  c.strokeStyle = rgb(BK); c.lineWidth = 15; c.beginPath(); c.moveTo(-180 - tw, -195 + bob); c.lineTo(-174 - tw, -208 + bob); c.stroke();
  // body
  c.fillStyle = rgb(OR); c.beginPath(); c.moveTo(-135, -125 + bob); c.bezierCurveTo(-140, -175 + bob, -60, -185 + bob, 20, -180 + bob); c.bezierCurveTo(90, -178 + bob, 140, -175 + bob, 150, -130 + bob);
  c.bezierCurveTo(150, -95 + bob, 110, -80 + bob, 40, -82 + bob); c.bezierCurveTo(-30, -80 + bob, -120, -78 + bob, -135, -125 + bob); c.fill();
  c.fillStyle = rgb(CR); c.beginPath(); c.moveTo(-70, -86 + bob); c.bezierCurveTo(-20, -74 + bob, 70, -74 + bob, 115, -92 + bob); c.bezierCurveTo(70, -84 + bob, -20, -84 + bob, -70, -86 + bob); c.fill();
  c.fillStyle = rgb(BK); for (let i = 0; i < 9; i++) { const sx = -110 + i * 28, top = -180 + bob + Math.abs(i - 4) * 1.5; c.beginPath(); c.moveTo(sx, top); c.quadraticCurveTo(sx + 14, top + 30, sx + 2, top + 62); c.quadraticCurveTo(sx + 4, top + 30, sx - 8, top + 2); c.fill(); }
  leg(-55, 0, OR, false); leg(110, Math.PI, OR, true);
  // head
  c.save(); c.translate(160, -170 + bob + (lie ? 20 : 0)); c.rotate((o.look || 0) * .25 + (g > 1.5 ? .12 : 0));
  c.fillStyle = rgb(OR); c.beginPath(); c.ellipse(0, 0, 58, 54, 0, 0, 7); c.fill();
  c.fillStyle = rgb(CR); c.beginPath(); c.moveTo(-50, 10); c.quadraticCurveTo(-70, 55, -30, 50); c.quadraticCurveTo(-45, 30, -50, 10); c.fill();
  for (const ex of [-22, 18]) { c.fillStyle = rgb(OR); c.beginPath(); c.arc(ex, -48, 17, 0, 7); c.fill(); c.fillStyle = rgb(BK); c.beginPath(); c.arc(ex, -48, 9, 0, 7); c.fill(); c.fillStyle = rgb(CR); c.beginPath(); c.arc(ex, -46, 5, 0, 7); c.fill(); }
  c.fillStyle = rgb(CR); c.beginPath(); c.ellipse(36, 22, 34, 24, 0, 0, 7); c.fill();
  c.fillStyle = rgb([70, 34, 28]); c.beginPath(); c.moveTo(56, 8); c.lineTo(72, 10); c.lineTo(64, 22); c.fill();
  c.fillStyle = rgb([255, 205, 60]); c.beginPath(); c.ellipse(20, -8, 11, 8, 0, 0, 7); c.fill(); c.fillStyle = rgb(BK); c.beginPath(); c.ellipse(23, -8, 4, 6, 0, 0, 7); c.fill();
  c.strokeStyle = rgb(BK); c.lineWidth = 6; for (let j = 0; j < 3; j++) { c.beginPath(); c.moveTo(-30 + j * 14, -40); c.lineTo(-22 + j * 14, -18); c.stroke(); }
  c.lineWidth = 5; for (let j = 0; j < 2; j++) { c.beginPath(); c.moveTo(-50, 0 + j * 14); c.lineTo(-24, 6 + j * 14); c.stroke(); }
  c.strokeStyle = 'rgba(255,255,255,.8)'; c.lineWidth = 2; for (let j = -1; j <= 1; j++) { c.beginPath(); c.moveTo(50, 30); c.lineTo(95, 30 + j * 10); c.stroke(); }
  c.restore(); c.restore();
}
const GR = [128, 124, 122], GR_D = [104, 100, 98];
export function elephant(c, x, y, s, o = {}) {
  const ph = o.ph || 0, g = o.gait ?? 1, f = o.face || 1, k = s / 300;
  c.save(); c.translate(x, y); c.scale(k * f, k); shadow(c, 0, 0, 170, .22);
  const bob = g ? Math.sin(ph * 2) * 3 : 0;
  const leg = (lx, off, col) => { const a = g ? Math.sin(ph + off) * .28 : 0; c.save(); c.translate(lx, -150 + bob); c.rotate(-a); c.fillStyle = rgb(col); c.beginPath(); c.roundRect(-26, 0, 52, 152, 18); c.fill(); c.fillStyle = rgb([200, 192, 180]); c.beginPath(); c.roundRect(-28, 136, 56, 16, 8); c.fill(); c.restore(); };
  leg(-80, Math.PI, GR_D); leg(70, 0, GR_D);
  c.fillStyle = rgb(GR); c.beginPath(); c.ellipse(0, -215 + bob, 160, 112, 0, 0, 7); c.fill();
  c.fillStyle = rgb(GR_D); c.beginPath(); c.ellipse(-10, -160 + bob, 140, 40, 0, 0, Math.PI); c.fill();
  c.strokeStyle = 'rgba(0,0,0,.12)'; c.lineWidth = 4; for (let i = 0; i < 6; i++) { c.beginPath(); c.arc(-120 + i * 30, -200 + bob, 30, 1.2, 2.0); c.stroke(); }
  c.strokeStyle = rgb(GR); c.lineWidth = 12; c.beginPath(); c.moveTo(-155, -230 + bob); c.quadraticCurveTo(-185, -180 + bob, -175, -140 + bob); c.stroke();
  leg(-50, 0, GR); leg(95, Math.PI, GR);
  // head, ear, trunk, tusk
  c.fillStyle = rgb(GR); c.beginPath(); c.ellipse(150, -250 + bob, 80, 75, 0, 0, 7); c.fill();
  const ef = Math.sin(ph * 1.3) * 6; c.fillStyle = rgb(GR_D); c.beginPath(); c.ellipse(105 + ef * .3, -240 + bob, 58, 72, -.2, 0, 7); c.fill(); c.fillStyle = rgb([196, 150, 150]); c.beginPath(); c.ellipse(110 + ef * .3, -238 + bob, 36, 50, -.2, 0, 7); c.fill();
  const sw = Math.sin(ph * .9) * 18; c.strokeStyle = rgb(GR); c.lineCap = 'round'; c.lineWidth = 34; c.beginPath(); c.moveTo(205, -235 + bob); c.bezierCurveTo(240, -170 + bob, 235 + sw * .3, -90 + bob, 210 + sw, -40 + bob); c.stroke();
  c.lineWidth = 20; c.beginPath(); c.moveTo(210 + sw, -40 + bob); c.lineTo(222 + sw, -22 + bob); c.stroke();
  c.strokeStyle = 'rgba(0,0,0,.15)'; c.lineWidth = 3; for (let i = 0; i < 7; i++) { const yy = -200 + i * 22 + bob; c.beginPath(); c.moveTo(218, yy); c.lineTo(240, yy + 4); c.stroke(); }
  c.strokeStyle = rgb([248, 240, 220]); c.lineWidth = 14; c.beginPath(); c.moveTo(200, -205 + bob); c.quadraticCurveTo(250, -185 + bob, 262, -205 + bob); c.stroke();
  c.fillStyle = rgb(BK); c.beginPath(); c.arc(178, -268 + bob, 7, 0, 7); c.fill();
  if (o.rider) { c.fillStyle = rgb([170, 30, 44]); c.beginPath(); c.roundRect(-70, -335 + bob, 130, 26, 8); c.fill(); c.fillStyle = rgb([235, 190, 60]); c.fillRect(-70, -315 + bob, 130, 6); person(c, 10, -330 + bob, 150, { pose: o.riderPose || 'sit', col: [85, 100, 58], t: o.t }); }
  c.restore();
}
// person(c, x, y, h, {ph, gait, face, pose: stand|walk|aim|binoc|point|sit|hush, col, skin})
export function person(c, x, y, h, o = {}) {
  const ph = o.ph || 0, g = o.gait || 0, f = o.face || 1, k = h / 200, col = o.col || [80, 100, 60], skin = o.skin || [150, 100, 70], pose = o.pose || (g ? 'walk' : 'stand');
  c.save(); c.translate(x, y); c.scale(k * f, k); if (pose !== 'sit') shadow(c, 0, 0, 36, .2);
  const lw = 16; c.lineCap = 'round';
  if (pose !== 'sit') { for (const [off, shadeK] of [[Math.PI, .8], [0, 1]]) { const a = g ? Math.sin(ph + off) * .45 : 0; c.strokeStyle = rgb(shade([60, 64, 70], shadeK)); c.lineWidth = lw; c.beginPath(); c.moveTo(0, -95); c.lineTo(Math.sin(a) * 50, -95 + Math.cos(a) * 50); c.lineTo(Math.sin(a) * 50 + Math.sin(a * .3) * 45, -5); c.stroke(); c.fillStyle = rgb([40, 30, 26]); c.beginPath(); c.ellipse(Math.sin(a) * 50 + 10, -4, 14, 7, 0, 0, 7); c.fill(); } }
  else { c.strokeStyle = rgb([60, 64, 70]); c.lineWidth = lw; c.beginPath(); c.moveTo(0, -95); c.lineTo(40, -90); c.lineTo(46, -40); c.stroke(); }
  c.fillStyle = rgb(col); c.beginPath(); c.roundRect(-24, -175, 48, 88, 16); c.fill();
  const arm = (shK, a1, a2) => { c.strokeStyle = rgb(shade(col, shK)); c.lineWidth = 13; c.beginPath(); c.moveTo(0, -160); const ex = Math.sin(a1) * 40, ey = -160 + Math.cos(a1) * 40; c.lineTo(ex, ey); c.lineTo(ex + Math.sin(a2) * 38, ey + Math.cos(a2) * 38); c.stroke(); c.fillStyle = rgb(skin); c.beginPath(); c.arc(ex + Math.sin(a2) * 40, ey + Math.cos(a2) * 40, 7, 0, 7); c.fill(); };
  if (pose === 'aim') { arm(.85, 1.35, 1.55); arm(1, 1.2, 1.7); c.strokeStyle = rgb([40, 40, 44]); c.lineWidth = 9; c.beginPath(); c.moveTo(10, -150); c.lineTo(110, -158); c.stroke(); c.lineWidth = 6; c.beginPath(); c.moveTo(40, -162); c.lineTo(70, -164); c.stroke(); }
  else if (pose === 'binoc') { arm(.85, 2.2, 3.3); arm(1, 2.0, 3.4); c.fillStyle = rgb([30, 30, 34]); c.beginPath(); c.roundRect(10, -222, 26, 16, 4); c.fill(); }
  else if (pose === 'point') { arm(.85, .2, .1); arm(1, 1.6, 1.6); }
  else if (pose === 'hush') { arm(.85, .2, .1); arm(1, 2.6, 3.6); }
  else { const a = g ? Math.sin(ph) * .4 : .1; arm(.85, -a, -a * .5); arm(1, a, a * .5); }
  c.fillStyle = rgb(skin); c.beginPath(); c.arc(4, -200, 22, 0, 7); c.fill();
  c.fillStyle = rgb(shade(col, .8)); c.beginPath(); c.ellipse(4, -216, 26, 10, 0, 0, 7); c.fill(); c.fillRect(-18, -226, 40, 12);
  c.fillStyle = rgb(BK); c.beginPath(); c.arc(16, -202, 3, 0, 7); c.fill();
  c.restore();
}
export function drone(c, x, y, s, t = 0) {
  c.save(); c.translate(x, y); c.scale(s / 100, s / 100);
  c.strokeStyle = '#2a2e36'; c.lineWidth = 7; c.beginPath(); c.moveTo(-46, 0); c.lineTo(46, 0); c.stroke();
  for (const sx of [-46, 46]) { c.fillStyle = '#2a2e36'; c.fillRect(sx - 6, -10, 12, 10); c.fillStyle = 'rgba(200,230,255,.45)'; c.beginPath(); c.ellipse(sx, -12, 34 * Math.abs(Math.cos(t * 40 + sx)), 4, 0, 0, 7); c.fill(); }
  c.fillStyle = '#353a44'; c.beginPath(); c.roundRect(-24, -6, 48, 20, 8); c.fill(); c.fillStyle = '#111'; c.beginPath(); c.arc(0, 20, 8, 0, 7); c.fill();
  c.fillStyle = Math.sin(t * 8) > 0 ? '#ff3030' : '#661010'; c.beginPath(); c.arc(18, 0, 3, 0, 7); c.fill(); c.restore();
}
export function jeep(c, x, y, s, t = 0, o = {}) {
  c.save(); c.translate(x, y); c.scale(s / 200 * (o.face || 1), s / 200); shadow(c, 0, 0, 110, .25);
  c.fillStyle = rgb(o.col || [70, 92, 60]); c.beginPath(); c.roundRect(-100, -80, 200, 50, 10); c.fill(); c.beginPath(); c.roundRect(-70, -120, 110, 44, 8); c.fill();
  c.fillStyle = 'rgba(190,230,255,.8)'; c.fillRect(-60, -112, 40, 28); c.fillRect(-12, -112, 44, 28);
  for (const wx of [-60, 60]) { c.fillStyle = '#1c1c1c'; c.beginPath(); c.arc(wx, -28, 26, 0, 7); c.fill(); c.fillStyle = '#888'; c.beginPath(); c.arc(wx, -28, 10, 0, 7); c.fill(); c.strokeStyle = '#555'; c.lineWidth = 3; const a = t * 12; c.beginPath(); c.moveTo(wx + Math.cos(a) * 10, -28 + Math.sin(a) * 10); c.lineTo(wx - Math.cos(a) * 10, -28 - Math.sin(a) * 10); c.stroke(); }
  if (o.siren) { c.fillStyle = Math.sin(t * 10) > 0 ? '#ff3344' : '#3355ff'; c.fillRect(-30, -130, 24, 10); }
  c.restore();
}
export function house(c, x, y, s, lit = 0, col = [230, 214, 190]) {
  c.save(); c.translate(x, y); c.scale(s / 100, s / 100);
  c.fillStyle = rgb(col); c.fillRect(-45, -60, 90, 60); c.fillStyle = rgb([190, 80, 60]); c.beginPath(); c.moveTo(-55, -58); c.lineTo(0, -100); c.lineTo(55, -58); c.fill();
  c.fillStyle = lit ? `rgba(255,214,110,${.6 + .4 * lit})` : '#5a4636'; c.fillRect(-30, -45, 20, 18); c.fillRect(10, -45, 20, 18); c.fillStyle = '#6b4a32'; c.fillRect(-8, -28, 16, 28);
  if (lit) { const g = c.createRadialGradient(0, -40, 0, 0, -40, 90); g.addColorStop(0, `rgba(255,210,120,${.35 * lit})`); g.addColorStop(1, 'rgba(255,210,120,0)'); c.fillStyle = g; c.fillRect(-90, -130, 180, 180); }
  c.restore();
}
export function camtrap(c, x, y, s, flash = 0) {
  c.save(); c.translate(x, y); c.scale(s / 100, s / 100); c.fillStyle = '#5b6a3a'; c.beginPath(); c.roundRect(-30, -40, 60, 80, 10); c.fill();
  c.fillStyle = '#222'; c.beginPath(); c.arc(0, -8, 14, 0, 7); c.fill(); c.fillStyle = '#6cf'; c.beginPath(); c.arc(-3, -11, 4, 0, 7); c.fill(); c.fillStyle = flash > 0 ? '#fff' : '#a22'; c.beginPath(); c.arc(16, -30, 4, 0, 7); c.fill();
  if (flash > 0) { c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(0, -8, 0, 0, -8, 260); g.addColorStop(0, `rgba(255,255,230,${.8 * flash})`); g.addColorStop(1, 'rgba(255,255,230,0)'); c.fillStyle = g; c.fillRect(-260, -270, 520, 520); }
  c.restore();
}
export function dart(c, x, y, s, ang = 0) { c.save(); c.translate(x, y); c.rotate(ang); c.scale(s / 100, s / 100); c.fillStyle = '#ddd'; c.fillRect(-40, -3, 70, 6); c.fillStyle = '#999'; c.beginPath(); c.moveTo(30, -3); c.lineTo(46, 0); c.lineTo(30, 3); c.fill(); c.fillStyle = '#ff3c8a'; c.beginPath(); c.moveTo(-40, 0); c.lineTo(-56, -12); c.lineTo(-48, 0); c.lineTo(-56, 12); c.fill(); c.restore(); }
export function fence(c, x0, x1, y, h, k = 1, col = '#c8ced6') { const n = Math.round((x1 - x0) / 60); for (let i = 0; i <= n; i++) { const kk = cl(k * (n + 3) - i); if (kk <= 0) continue; const x = x0 + i * 60; c.fillStyle = col; c.fillRect(x - 4, y - h * kk, 8, h * kk); } if (k > .3) { c.strokeStyle = 'rgba(200,206,214,.8)'; c.lineWidth = 2; for (let j = 1; j <= 4; j++) { c.beginPath(); c.moveTo(x0, y - h * j / 5); c.lineTo(lerp(x0, x1, cl(k)), y - h * j / 5); c.stroke(); } } }
export function tower(c, x, y, s) { c.save(); c.translate(x, y); c.scale(s / 100, s / 100); c.strokeStyle = '#8a6040'; c.lineWidth = 8; c.beginPath(); c.moveTo(-40, 0); c.lineTo(-25, -180); c.moveTo(40, 0); c.lineTo(25, -180); c.moveTo(-36, -60); c.lineTo(36, -120); c.moveTo(36, -60); c.lineTo(-36, -120); c.stroke(); c.fillStyle = '#9b6e48'; c.fillRect(-45, -200, 90, 24); c.fillStyle = '#6e4a30'; c.beginPath(); c.moveTo(-55, -230); c.lineTo(0, -262); c.lineTo(55, -230); c.fill(); c.restore(); }
export function cage(c, x, y, s, bait = true) { c.save(); c.translate(x, y); c.scale(s / 100, s / 100); if (bait) { c.fillStyle = '#c33'; c.beginPath(); c.ellipse(0, -14, 20, 10, 0, 0, 7); c.fill(); } c.strokeStyle = '#c0c4cc'; c.lineWidth = 5; c.strokeRect(-70, -90, 140, 90); for (let i = -50; i <= 50; i += 20) { c.beginPath(); c.moveTo(i, -90); c.lineTo(i, 0); c.stroke(); } c.restore(); }
export function heat(c, x, y, r, a = .6) { c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(255,220,80,${a})`); g.addColorStop(.4, `rgba(255,110,20,${a * .7})`); g.addColorStop(1, 'rgba(255,40,0,0)'); c.fillStyle = g; c.fillRect(x - r, y - r, r * 2, r * 2); c.restore(); }
export function soundWaves(c, x, y, t, col = [255, 80, 100], n = 3, max = 160, dir = 0, spread = .9) { for (let i = 0; i < n; i++) { const r = ((t * 120 + i * max / n) % max) + 10; c.strokeStyle = rgb(col, 1 - r / max); c.lineWidth = 5; c.beginPath(); c.arc(x, y, r, dir - spread, dir + spread); c.stroke(); } }

// ---------------------------------------------------------------- motion graphics (panel coords)
// Tamil letters on maps and diagrams (only used when a page writes Tamil; pages that write none look as before)
try { const f = new FontFace('Ta', `url(${new URL('../engine/tamil.ttf', import.meta.url)})`, { unicodeRange: 'U+0B80-0BFF' }); document.fonts.add(await f.load()); } catch (e) { }
export const UI = { font: 'Ta, "Arial Black", Arial, sans-serif', bg: 'rgba(14,20,56,.92)', cy: [54, 214, 255], yl: [255, 216, 74], mg: [255, 70, 160], gr: [70, 230, 150], rd: [255, 80, 100], wh: [255, 255, 255] };
export function text(c, s, x, y, size, col = UI.wh, k = 1, align = 'center', glow = 0) { if (k <= 0) return; c.save(); c.globalAlpha = cl(k); c.translate(x, y); c.scale(lerp(.6, 1, E.back(cl(k))), lerp(.6, 1, E.back(cl(k)))); c.font = `900 ${size}px ${UI.font}`; c.textAlign = align; c.textBaseline = 'middle'; if (glow) { c.shadowColor = rgb(col); c.shadowBlur = glow; } c.fillStyle = rgb(col); c.fillText(s, 0, 0); c.restore(); }
export function card(c, x, y, w, h, col = UI.cy, k = 1, r = 22) { if (k <= 0) return; c.save(); c.globalAlpha = cl(k * 1.5); c.translate(x + w / 2, y + h / 2); const sc = E.back(cl(k)); c.scale(sc, sc); c.fillStyle = UI.bg; c.strokeStyle = rgb(col); c.lineWidth = 4; c.shadowColor = rgb(col, .6); c.shadowBlur = 18; c.beginPath(); c.roundRect(-w / 2, -h / 2, w, h, r); c.fill(); c.shadowBlur = 0; c.stroke(); c.restore(); }
// barChart({x,y,w,h, items:[[label,value,col?]], max, t, t0, unit, title, horizontal})
export function barChart(c, o) {
  const { x, y, w, h, items, t, t0 = 0, unit = '', title } = o; const max = o.max || Math.max(...items.map(i => i[1])); const n = items.length;
  if (title) text(c, title, x + w / 2, y - 26, 30, UI.yl, prog(t, t0, t0 + .4));
  c.strokeStyle = 'rgba(255,255,255,.25)'; c.lineWidth = 2; for (let i = 0; i <= 4; i++) { const yy = y + h - h * i / 4; c.beginPath(); c.moveTo(x, yy); c.lineTo(x + w, yy); c.stroke(); }
  const bw = w / n * .6; items.forEach(([lab, v, col], i) => {
    const k = prog(t, t0 + .3 + i * .18, t0 + 1.2 + i * .18, E.out); const bh = h * v / max * k, bx = x + (i + .2) * w / n;
    const g = c.createLinearGradient(0, y + h - bh, 0, y + h); const cc = col || [UI.cy, UI.mg, UI.yl, UI.gr, UI.rd][i % 5]; g.addColorStop(0, rgb(cc)); g.addColorStop(1, rgb(shade(cc, .6)));
    c.fillStyle = g; c.beginPath(); c.roundRect(bx, y + h - bh, bw, bh, [10, 10, 0, 0]); c.fill();
    text(c, `${Math.round(v * k)}${unit}`, bx + bw / 2, y + h - bh - 20, 24, UI.wh, k); text(c, lab, bx + bw / 2, y + h + 24, 20, UI.wh, prog(t, t0, t0 + .4));
  });
}
export function lineChart(c, o) {
  const { x, y, w, h, pts, t, t0 = 0, col = UI.cy, title, labels = [] } = o; const max = o.max || Math.max(...pts), min = o.min ?? 0;
  if (title) text(c, title, x + w / 2, y - 26, 30, UI.yl, prog(t, t0, t0 + .4));
  c.strokeStyle = 'rgba(255,255,255,.2)'; c.lineWidth = 2; for (let i = 0; i <= 4; i++) { const yy = y + h * i / 4; c.beginPath(); c.moveTo(x, yy); c.lineTo(x + w, yy); c.stroke(); }
  const k = prog(t, t0 + .3, t0 + 2.2, E.inOut); const P = i => [x + w * i / (pts.length - 1), y + h - h * (pts[i] - min) / (max - min)];
  const n = (pts.length - 1) * k; c.strokeStyle = rgb(col); c.lineWidth = 6; c.lineJoin = 'round'; c.shadowColor = rgb(col); c.shadowBlur = 12; c.beginPath();
  for (let i = 0; i <= Math.floor(n); i++) { const p = P(i); i ? c.lineTo(...p) : c.moveTo(...p); }
  if (n % 1 > 0) { const a = P(Math.floor(n)), b = P(Math.ceil(n)); c.lineTo(lerp(a[0], b[0], n % 1), lerp(a[1], b[1], n % 1)); } c.stroke(); c.shadowBlur = 0;
  labels.forEach((l, i) => text(c, l, P(i)[0], y + h + 24, 18, UI.wh, prog(t, t0, t0 + .4)));
}
export function donut(c, o) {
  const { x, y, r, parts, t, t0 = 0, title } = o; const tot = parts.reduce((a, p) => a + p[1], 0); let a0 = -Math.PI / 2; const k = prog(t, t0 + .2, t0 + 1.6);
  parts.forEach(([lab, v, col], i) => { const a1 = a0 + Math.PI * 2 * v / tot * k; c.strokeStyle = rgb(col || [UI.cy, UI.mg, UI.yl, UI.gr][i % 4]); c.lineWidth = r * .35; c.beginPath(); c.arc(x, y, r, a0, a1); c.stroke(); a0 = a1; });
  if (title) text(c, title, x, y, r * .3, UI.wh, prog(t, t0 + 1, t0 + 1.4));
}
// flow({nodes:[{x,y,w,h,label,sub,col}], edges:[[i,j]], t, t0, step}) — nodes pop in turn, arrows draw on
export function flow(c, o) {
  const { nodes, edges = [], t, t0 = 0, step = .7 } = o;
  edges.forEach(([i, j], n) => { const A = nodes[i], B = nodes[j], k = prog(t, t0 + (j) * step - .2, t0 + j * step + .2, E.linear); if (k <= 0) return;
    const ax = A.x + A.w / 2, ay = A.y + A.h / 2, bx = B.x + B.w / 2, by = B.y + B.h / 2; const dx = bx - ax, dy = by - ay, L = Math.hypot(dx, dy); const sx = ax + dx / L * (A.w / 2 + 8), sy = ay + dy / L * (A.h / 2 + 8), ex = bx - dx / L * (B.w / 2 + 14), ey = by - dy / L * (B.h / 2 + 14);
    const px = lerp(sx, ex, k), py = lerp(sy, ey, k); c.strokeStyle = rgb(UI.cy); c.lineWidth = 5; c.setLineDash([12, 8]); c.lineDashOffset = -t * 40; c.beginPath(); c.moveTo(sx, sy); c.lineTo(px, py); c.stroke(); c.setLineDash([]);
    if (k > .95) { const an = Math.atan2(dy, dx); c.fillStyle = rgb(UI.cy); c.beginPath(); c.moveTo(ex + Math.cos(an) * 10, ey + Math.sin(an) * 10); c.lineTo(ex - Math.cos(an - .5) * 18, ey - Math.sin(an - .5) * 18); c.lineTo(ex - Math.cos(an + .5) * 18, ey - Math.sin(an + .5) * 18); c.fill(); } });
  nodes.forEach((N, i) => { const k = prog(t, t0 + i * step, t0 + i * step + .45, E.linear); card(c, N.x, N.y, N.w, N.h, N.col || UI.cy, k); if (k > .5) { text(c, N.label, N.x + N.w / 2, N.y + N.h / 2 - (N.sub ? 14 : 0), N.fs || 30, UI.wh, k); if (N.sub) text(c, N.sub, N.x + N.w / 2, N.y + N.h / 2 + 22, 20, N.col || UI.cy, k); }
    if (N.icon && k > .5) N.icon(c, N.x + N.w / 2, N.y - 10, k); });
}
// raceBars({x,y,w,h,rows:[{label,val,col}], t, t0, title}) — horizontal bars that both grow AND
// re-order by rank as the value animates in, like a live scoreboard (good for "X vs Y after N years").
export function raceBars(c, o) {
  const { x, y, w, h, rows, t, t0 = 0, title, unit = '' } = o; const max = Math.max(...rows.map(r => r.val)); const rh = h / rows.length;
  if (title) text(c, title, x + w / 2, y - 26, 30, UI.yl, prog(t, t0, t0 + .4));
  const k = prog(t, t0 + .25, t0 + 1.8, E.out);
  const sorted = rows.map((r, i) => ({ ...r, i })).sort((a, b) => b.val * k - a.val * k);
  sorted.forEach((r, rank) => {
    const yy = lerp(r.i * rh, rank * rh, prog(t, t0 + .2, t0 + 1.3, E.inOut)) + y; // rows slide to their new rank
    const bw = w * .78 * r.val * k / max, cc = r.col || [UI.cy, UI.mg, UI.yl, UI.gr, UI.rd][r.i % 5];
    const g = c.createLinearGradient(x, 0, x + bw, 0); g.addColorStop(0, rgb(shade(cc, .7))); g.addColorStop(1, rgb(cc));
    c.fillStyle = g; c.beginPath(); c.roundRect(x, yy + rh * .12, Math.max(2, bw), rh * .64, 12); c.fill();
    text(c, r.label, x - 14, yy + rh / 2, 22, UI.wh, 1, 'right'); text(c, `${Math.round(r.val * k)}${unit}`, x + bw + 46, yy + rh / 2, 24, cc, prog(t, t0 + .3, t0 + .7));
    if (rank !== r.i && k > .3) text(c, rank < r.i ? '▲' : '▼', x - 46, yy + rh / 2, 22, rank < r.i ? UI.gr : UI.rd, 1);
  });
}
// gauge({x,y,r,val,max,t,t0,label,col}) — a needle swings past the target and settles, with a pulse on arrival
export function gauge(c, o) {
  const { x, y, r, val, max, t, t0 = 0, label, col = UI.cy } = o; const a0 = Math.PI * .8, a1 = Math.PI * 2.2;
  c.strokeStyle = 'rgba(255,255,255,.18)'; c.lineWidth = r * .16; c.beginPath(); c.arc(x, y, r, a0, a1); c.stroke();
  const frac = cl(val / max); const kArr = prog(t, t0 + .2, t0 + 1.3, E.out);
  c.strokeStyle = rgb(col); c.beginPath(); c.arc(x, y, r, a0, a0 + (a1 - a0) * frac * kArr); c.stroke();
  const overshoot = 1 + .18 * Math.max(0, 1 - Math.abs(t - (t0 + 1.3)) * 3) * (t > t0 + 1.0 && t < t0 + 1.6 ? 1 : 0); // brief swing-past wobble as it settles
  const ang = a0 + (a1 - a0) * frac * kArr * overshoot; const nx = x + Math.cos(ang) * r * .82, ny = y + Math.sin(ang) * r * .82;
  c.strokeStyle = rgb(UI.wh); c.lineWidth = 6; c.lineCap = 'round'; c.beginPath(); c.moveTo(x, y); c.lineTo(nx, ny); c.stroke();
  c.fillStyle = rgb(UI.wh); c.beginPath(); c.arc(x, y, 10, 0, 7); c.fill();
  if (label) text(c, label, x, y + r * .5, r * .22, UI.wh, prog(t, t0, t0 + .4));
}
// iconArray({x,y,cols,rows,n,hi,draw,t,t0,gap}) — icons fill in one by one; the first `hi` get a
// highlight colour/pulse (e.g. "6 out of 10 failed"), draw(ctx,x,y,s,isHi) draws one icon
export function iconArray(c, o) {
  const { x, y, cols, rows, n, hi = 0, draw, t, t0 = 0, gap = 70, size = 26 } = o;
  for (let i = 0; i < n; i++) { const k = prog(t, t0 + i * .08, t0 + i * .08 + .35, E.back); if (k <= 0) continue;
    const cx = x + (i % cols) * gap, cy = y + Math.floor(i / cols) * gap, isHi = i < hi;
    c.save(); c.translate(cx, cy); c.scale(k, k); draw(c, 0, 0, size, isHi); c.restore(); }
}
export function callout(c, x, y, tx, ty, label, t, t0 = 0, col = UI.yl) { const k = prog(t, t0, t0 + .5); if (k <= 0) return; c.strokeStyle = rgb(col); c.lineWidth = 3; c.beginPath(); c.moveTo(x, y); c.lineTo(lerp(x, tx, k), lerp(y, ty, k)); c.stroke(); c.fillStyle = rgb(col); c.beginPath(); c.arc(x, y, 7, 0, 7); c.fill(); if (k > .9) { c.font = `900 24px ${UI.font}`; const w = c.measureText(label).width + 28; card(c, tx - w / 2, ty - 22, w, 44, col, prog(t, t0 + .4, t0 + .8)); text(c, label, tx, ty + 1, 22, UI.wh, prog(t, t0 + .5, t0 + .9)); } }
export function counter(c, x, y, to, t, t0 = 0, dur = 1.6, size = 120, col = UI.yl, suffix = '') { const k = prog(t, t0, t0 + dur, E.out); text(c, `${Math.round(to * k)}${suffix}`, x, y, size, col, prog(t, t0, t0 + .3), 'center', 24); }
export function xMark(c, x, y, s, k, col = UI.rd) { if (k <= 0) return; c.strokeStyle = rgb(col); c.lineWidth = s * .2; c.lineCap = 'round'; const a = s * E.back(cl(k)); c.beginPath(); c.moveTo(x - a, y - a); c.lineTo(x + a, y + a); c.moveTo(x + a, y - a); c.lineTo(x - a, y + a); c.stroke(); }
export function check(c, x, y, s, k, col = UI.gr) { if (k <= 0) return; c.strokeStyle = rgb(col); c.lineWidth = s * .2; c.lineCap = 'round'; c.lineJoin = 'round'; const kk = cl(k); c.beginPath(); c.moveTo(x - s, y); c.lineTo(x - s * .3, y + s * .7 * Math.min(1, kk * 2)); if (kk > .5) c.lineTo(lerp(x - s * .3, x + s, (kk - .5) * 2), lerp(y + s * .7, y - s * .8, (kk - .5) * 2)); c.stroke(); }
export function clock(c, x, y, r, k, label, col = UI.rd) { c.fillStyle = UI.bg; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); c.strokeStyle = 'rgba(255,255,255,.25)'; c.lineWidth = r * .14; c.beginPath(); c.arc(x, y, r * .82, 0, 7); c.stroke(); c.strokeStyle = rgb(col); c.beginPath(); c.arc(x, y, r * .82, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * k); c.stroke(); if (label) text(c, label, x, y, r * .36, UI.wh); }
