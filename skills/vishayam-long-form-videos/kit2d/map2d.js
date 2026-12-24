// map2d.js — exact-place maps with d3-geo (Mercator). Smooth zoom between views, state highlight, pins at real lat/lon,
// dashed route with an optional walker. Data: districts.json (2011 census districts with state names; do NOT label new districts from it).
import { geoMercator, geoOrthographic, geoPath, geoGraticule10, geoContains } from 'd3-geo';
import * as K from './kit2d.js';
let DATA = null, STATES = null, WORLD = null;
export async function load(url = './districts.json') {
  DATA = await (await fetch(url)).json();
  STATES = {}; for (const f of DATA.features) (STATES[f.properties.s] ||= []).push(f);
  return DATA;
}
// view: {lon, lat, span}  span = degrees of longitude visible across the width
// o = {views:[[t, view], ...], highlight:'Tamil Nadu', pins:[{name, lon, lat, at, col, side}], route:{from, to, t0, t1, walker:'tiger'|'elephant'|null},
//      t, title, sea, land, hiCol}
export function draw(c, W, H, o) {
  const t = o.t; const v = K.key(t, o.views.map(([tt, vw, e]) => [tt, [vw.lon, vw.lat, Math.log(vw.span)], e]));
  const span = Math.exp(v[2]); const proj = geoMercator().center([v[0], v[1]]).translate([W / 2, H / 2]).scale(W / (span * Math.PI / 180));
  const gp = geoPath(proj, c);
  c.fillStyle = o.sea || '#0d2a5a'; c.fillRect(0, 0, W, H);
  // ocean grid
  c.strokeStyle = 'rgba(120,170,255,.08)'; c.lineWidth = 1; for (let lo = Math.floor(v[0] - span); lo <= v[0] + span; lo += span > 12 ? 5 : 1) { const a = proj([lo, v[1] - 40]), b = proj([lo, v[1] + 40]); c.beginPath(); c.moveTo(a[0], a[1]); c.lineTo(b[0], b[1]); c.stroke(); }
  const hl = o.highlight, hk = o.hiAt != null ? K.prog(t, o.hiAt, o.hiAt + .8) : 1;
  // main state: its own colour (gold by default), other states dimmed, glowing pulsing border
  const HC = o.hiCol || [255, 200, 70];
  for (const [st, fs] of Object.entries(STATES)) { if (st === hl) continue; c.beginPath(); for (const f of fs) gp(f);
    c.fillStyle = hl ? `rgba(46,96,70,${1 - .35 * hk})` : (o.land || '#2e6e4c'); c.fill(); c.strokeStyle = 'rgba(170,230,190,.14)'; c.lineWidth = .8; c.stroke(); }
  if (hl && STATES[hl]) { c.beginPath(); for (const f of STATES[hl]) gp(f);
    c.fillStyle = `rgb(${Math.round(K.lerp(46, HC[0], hk))},${Math.round(K.lerp(110, HC[1], hk))},${Math.round(K.lerp(76, HC[2], hk))})`; c.fill();
    const pu = .6 + .4 * Math.sin(t * 4); c.save(); c.shadowColor = `rgba(${HC},${.95 * hk})`; c.shadowBlur = 30 * pu; c.fill(); c.restore(); c.strokeStyle = `rgba(120,70,0,${.35 * hk})`; c.lineWidth = 1; c.stroke(); }
  // the exact area of the place in its own colour: the district that contains o.area.lon/lat (no district name shown: 2011 data)
  if (o.area && t >= (o.area.at ?? 0)) { const A = o.area, ak = K.prog(t, A.at ?? 0, (A.at ?? 0) + .7), AC = A.col || [64, 220, 255];
    A._f ||= DATA.features.find(f => geoContains(f, [A.lon, A.lat]));
    if (A._f) { c.save(); c.beginPath(); gp(A._f); c.globalAlpha = ak; c.shadowColor = `rgba(${AC},.9)`; c.shadowBlur = 26 * (.6 + .4 * Math.sin(t * 5)); c.fillStyle = `rgb(${AC})`; c.fill(); c.restore();
      c.strokeStyle = `rgba(255,255,255,${.9 * ak})`; c.lineWidth = 2.5; c.setLineDash([10, 7]); c.lineDashOffset = -t * 30; c.beginPath(); gp(A._f); c.stroke(); c.setLineDash([]); } }
  if (o.districtLines) { c.strokeStyle = 'rgba(255,255,255,.12)'; c.lineWidth = .8; for (const f of (STATES[hl] || [])) { c.beginPath(); gp(f); c.stroke(); } }
  if (hl && o.hiLabel !== false && (o.hiLabelAt == null || t > o.hiLabelAt) && hk > .3) { const fs = STATES[hl] || []; let sx = 0, sy = 0, n = 0; for (const f of fs) { const ct = gp.centroid(f); if (isFinite(ct[0])) { sx += ct[0]; sy += ct[1]; n++; } } if (n) K.text(c, (o.hiText || hl).toUpperCase(), sx / n, sy / n + (o.hiDy || 0), Math.min(46, W / 22), o.hiTextCol || [20, 28, 70], hk, 'center', 0); }
  // route
  if (o.route) { const R = o.route, A = proj([R.from[0], R.from[1]]), B = proj([R.to[0], R.to[1]]); const k = K.prog(t, R.t0, R.t1, K.E.inOut); const mx = (A[0] + B[0]) / 2, my = Math.min(A[1], B[1]) - Math.hypot(B[0] - A[0], B[1] - A[1]) * .35;
    const Q = u => [(1 - u) ** 2 * A[0] + 2 * (1 - u) * u * mx + u * u * B[0], (1 - u) ** 2 * A[1] + 2 * (1 - u) * u * my + u * u * B[1]];
    if (k > 0) { c.strokeStyle = 'rgba(255,216,74,1)'; c.lineWidth = 5; c.setLineDash([12, 10]); c.beginPath(); for (let i = 0; i <= 60 * k; i++) { const p = Q(i / 60); i ? c.lineTo(...p) : c.moveTo(...p); } c.stroke(); c.setLineDash([]);
      if (R.walker) { const p = Q(k), p2 = Q(Math.min(1, k + .02)); const face = p2[0] >= p[0] ? 1 : -1; const s = Math.min(90, W / 13); if (R.walker === 'tiger') K.tiger(c, p[0], p[1] - 4, s, { ph: t * 9, gait: k < 1 ? 1 : 0, face }); else K.elephant(c, p[0], p[1] - 4, s, { ph: t * 5, gait: k < 1 ? 1 : 0, face }); } } }
  // pins
  for (const P of (o.pins || [])) { if (t < P.at) continue; const k = K.prog(t, P.at, P.at + .5, K.E.back); const [x, y] = proj([P.lon, P.lat]); const col = P.col || [255, 80, 100];
    const ph = Math.max(0, ((t - P.at) % 1.2) / 1.2); for (const r of [ph * 46, ((ph + .5) % 1) * 46]) { c.strokeStyle = `rgba(${col},${1 - r / 46})`; c.lineWidth = 4; c.beginPath(); c.arc(x, y, r, 0, 7); c.stroke(); }
    c.save(); c.translate(x, y); c.scale(k, k); c.fillStyle = `rgb(${col})`; c.beginPath(); c.moveTo(0, 0); c.bezierCurveTo(-16, -22, -16, -40, 0, -42); c.bezierCurveTo(16, -40, 16, -22, 0, 0); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.arc(0, -28, 6, 0, 7); c.fill(); c.restore();
    if (k > .5) { const side = P.side || 1; c.font = `900 28px ${K.UI.font}`; const w = c.measureText(P.name).width + 26; const lx = x + side * (w / 2 + 22), ly = y - 30; K.card(c, lx - w / 2, ly - 22, w, 44, col, k); K.text(c, P.name, lx, ly + 1, 26, [255, 255, 255], k); } }
  if (o.title) K.text(c, o.title, W / 2, 46, 34, K.UI.yl, K.prog(t, 0, .4));
  return proj;
}

// ---------- 2D globe (orthographic). loadWorld() once, then globe(c, W, H, o)
// o = {t, views:[[t,{lon,lat,r}],...]  (r = globe radius as a fraction of H/2; r>1 zooms in), highlight:'India', pins:[{name,lon,lat,at}]}
export async function loadWorld(url = './world110m.json') { WORLD = await (await fetch(url)).json(); return WORLD; }
export function globe(c, W, H, o) {
  const t = o.t; const v = K.key(t, o.views.map(([tt, vw, e]) => [tt, [vw.lon, vw.lat, Math.log(vw.r)], e]));
  const R = Math.exp(v[2]) * H / 2; const proj = geoOrthographic().rotate([-v[0], -v[1]]).translate([W / 2, H / 2]).scale(R).clipAngle(90); const gp = geoPath(proj, c);
  const bg = c.createRadialGradient(W / 2, H / 2, 0, W / 2, H / 2, W * .7); bg.addColorStop(0, '#0b1640'); bg.addColorStop(1, '#03050f'); c.fillStyle = bg; c.fillRect(0, 0, W, H);
  for (let i = 0; i < 90; i++) { const x = (i * 137.51) % W, y = (i * 71.3) % H; c.fillStyle = `rgba(255,255,255,${.25 + .5 * ((i * 7) % 10) / 10 * (.6 + .4 * Math.sin(t * 2 + i))})`; c.fillRect(x, y, 1.6, 1.6); }
  const at = c.createRadialGradient(W / 2, H / 2, R * .95, W / 2, H / 2, R * 1.18); at.addColorStop(0, 'rgba(90,180,255,.55)'); at.addColorStop(1, 'rgba(90,180,255,0)'); c.fillStyle = at; c.fillRect(0, 0, W, H);
  const oc = c.createRadialGradient(W / 2 - R * .35, H / 2 - R * .35, R * .1, W / 2, H / 2, R); oc.addColorStop(0, '#2c74c9'); oc.addColorStop(1, '#0b2c66'); c.fillStyle = oc; c.beginPath(); gp({ type: 'Sphere' }); c.fill();
  c.strokeStyle = 'rgba(160,210,255,.15)'; c.lineWidth = 1; c.beginPath(); gp(geoGraticule10()); c.stroke();
  const hl = o.highlight, HC = o.hiCol || [255, 200, 70], hk = o.hiAt != null ? K.prog(t, o.hiAt, o.hiAt + .8) : 1;
  for (const f of WORLD.features) { if (f.properties.n === hl) continue; c.beginPath(); gp(f); c.fillStyle = '#3f8f5c'; c.fill(); c.strokeStyle = 'rgba(220,255,230,.35)'; c.lineWidth = .8; c.stroke(); }
  const H1 = WORLD.features.find(f => f.properties.n === hl);
  if (H1) { c.beginPath(); gp(H1); c.fillStyle = `rgb(${Math.round(K.lerp(63, HC[0], hk))},${Math.round(K.lerp(143, HC[1], hk))},${Math.round(K.lerp(92, HC[2], hk))})`; c.fill();
    c.save(); c.shadowColor = `rgba(${HC},.9)`; c.shadowBlur = 18 * (.6 + .4 * Math.sin(t * 4)); c.strokeStyle = '#fffbe8'; c.lineWidth = 2.5; c.stroke(); c.restore(); }
  const sh = c.createRadialGradient(W / 2 - R * .45, H / 2 - R * .45, R * .2, W / 2, H / 2, R * 1.02); sh.addColorStop(0, 'rgba(255,255,255,.10)'); sh.addColorStop(.6, 'rgba(0,0,0,0)'); sh.addColorStop(1, 'rgba(0,0,20,.55)'); c.fillStyle = sh; c.beginPath(); gp({ type: 'Sphere' }); c.fill();
  for (const P of (o.pins || [])) { if (t < P.at) continue; const p = proj([P.lon, P.lat]); if (!p) continue; const k = K.prog(t, P.at, P.at + .5, K.E.back); const ph = ((t - P.at) % 1.2) / 1.2;
    c.strokeStyle = `rgba(255,80,100,${1 - ph})`; c.lineWidth = 3; c.beginPath(); c.arc(p[0], p[1], 6 + ph * 30, 0, 7); c.stroke(); c.fillStyle = '#ff5064'; c.beginPath(); c.arc(p[0], p[1], 6 * k, 0, 7); c.fill();
    if (P.name && k > .5) K.text(c, P.name, p[0] + 16, p[1] - 18, 24, [255, 255, 255], k, 'left', 10); }
  return proj;
}
// Globe spin → India map with the main state in its own colour → zoom into that state.
// o = {t, state:'Tamil Nadu', lon, lat (place to end on), tSwitch (globe→map, ~2.6 s), tZoom (start state zoom), pins}
export function globeToState(c, W, H, o) {
  // o.skipFullCountry: true (recommended default when the whole video is already about one
  // named state) goes almost straight to the zoomed state/area instead of holding on a full
  // country view first - a bare highlight flash (~0.2s) then push in, not a multi-second dwell.
  const t = o.t, ts = o.tSwitch ?? 2.6;
  const skip = o.skipFullCountry ?? false;
  const tz = o.tZoom ?? (skip ? ts + 0.2 : ts + 1.0);
  const startSpan = skip ? 26 : 56;               // skip: start already much closer in, not full India width
  const midSpan = skip ? 20 : 52;
  if (t < ts + .5) globe(c, W, H, { t, highlight: 'India', views: [[0, { lon: o.startLon ?? 10, lat: 15, r: .8 }], [ts * .75, { lon: 79, lat: 20, r: 1.0 }, K.E.inOut], [ts + .5, { lon: 79, lat: 21, r: 2.6 }, K.E.in]] });
  if (t > ts) { c.save(); c.globalAlpha = K.prog(t, ts, ts + .5);
    draw(c, W, H, { t, highlight: o.state, hiAt: ts + .4, views: [[ts, { lon: o.lon, lat: o.lat, span: startSpan }], [tz, { lon: o.lon, lat: o.lat, span: midSpan }], [tz + (skip ? 1.2 : 1.8), { lon: o.lon, lat: o.lat, span: o.span ?? 9 }, K.E.inOut]], pins: o.pins || [] }); c.restore(); }
}
