// cine.js -- the cinematic "everyman" Short style (owner's default for all Shorts from 28 Nov 2026).
// Needs a global paused GSAP timeline `tl` and kit.js (K) loaded first. See hf-shorts/README.md "Cinematic style".
// who(o)            one character drawing (head centre 0,0): o = {light:[x,y], rim, lid 0-1, brow -1 sad..+1 angry,
//                   mouth frown|wobble|flat|smile|o|grin, look:[x,y], pupil, sweat, glow:[x,y,colour]}
// actor(id,x,y,s,base,exps,first)  stacked expressions; ex(id,from,to,t) crossfades; blink(id,t); breathe(id,t0,t1); react(id,t)
// xf(from,to,t,life) smooth scene change (dissolve + slow push-in); txt(sel,html,t,until) title words
var uid = 0;

// ---------- the everyman: round beige head, one orange curl, big tired eyes (head centre = 0,0) ----------
function who(o) {
  var id = "w" + (uid++), L = o.light || [-1, -0.3], rim = o.rim || "#ffcf8a";
  var lx = (o.look || [0, 0])[0], ly = (o.look || [0, 0])[1], lid = o.lid == null ? 0.25 : o.lid, i, d;
  var g = '<defs><radialGradient id="' + id + 's" cx="' + (0.5 + L[0] * 0.18) + '" cy="' + (0.42 + L[1] * 0.15) + '" r=".75"><stop offset="0" stop-color="#efe3cf"/><stop offset=".6" stop-color="#c9b597"/><stop offset="1" stop-color="#5e4e3c"/></radialGradient>' +
    '<clipPath id="' + id + 'c"><ellipse rx="150" ry="142"/></clipPath>' +
    '<radialGradient id="' + id + 'e" cx=".5" cy=".4" r=".7"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#cfc8bc"/></radialGradient></defs>';
  g += '<path d="M-120,120 Q-170,190 -175,340 L175,340 Q170,190 120,120 Q0,170 -120,120Z" fill="url(#' + id + 's)" stroke="#1a120c" stroke-width="6"/>';
  g += '<ellipse cx="' + L[0] * 8 + '" cy="' + L[1] * 8 + '" rx="154" ry="146" fill="' + rim + '" opacity=".85"/>';
  g += '<ellipse rx="150" ry="142" fill="url(#' + id + 's)" stroke="#1a120c" stroke-width="6"/>';
  var curl = "M-6,-140 C-30,-190 30,-210 34,-176 C36,-156 10,-152 6,-168";
  g += '<path d="' + curl + '" fill="none" stroke="#1a120c" stroke-width="20" stroke-linecap="round"/><path d="' + curl + '" fill="none" stroke="#f08a24" stroke-width="11" stroke-linecap="round"/>';
  for (i = 0; i < 2; i++) {
    d = i ? 1 : -1; var ex = d * 58, ey = -8, tilt = (o.brow || 0) * d, top = ey - 50 + lid * 90;
    g += '<clipPath id="' + id + 'k' + i + '"><ellipse cx="' + ex + '" cy="' + ey + '" rx="42" ry="48"/></clipPath>';
    g += '<ellipse cx="' + ex + '" cy="' + ey + '" rx="44" ry="50" fill="url(#' + id + 'e)" stroke="#1a120c" stroke-width="5"/>';
    g += '<circle cx="' + (ex + lx) + '" cy="' + (ey + ly + 6) + '" r="' + (o.pupil || 13) + '" fill="#120c08"/><circle cx="' + (ex + lx + 5) + '" cy="' + (ey + ly) + '" r="5" fill="#fff"/>';
    g += '<path d="M' + (ex - 48) + ',' + (ey - 54) + ' L' + (ex + 48) + ',' + (ey - 54) + ' L' + (ex + 48) + ',' + (top - tilt * 14) + ' Q' + ex + ',' + (top + 20) + ' ' + (ex - 48) + ',' + (top + tilt * 14) + ' Z" fill="#cbb796" clip-path="url(#' + id + 'k' + i + ')"/>';
    g += '<path d="M' + (ex - 46) + ',' + (top + 2 + tilt * 14) + ' Q' + ex + ',' + (top + 18) + ' ' + (ex + 46) + ',' + (top + 2 - tilt * 14) + '" stroke="#1a120c" stroke-width="6" fill="none" stroke-linecap="round"/>';
    g += '<path d="M' + (ex - 36) + ',' + (ey + 52) + ' Q' + ex + ',' + (ey + 72) + ' ' + (ex + 36) + ',' + (ey + 52) + '" stroke="#6a4a6a" stroke-width="7" fill="none" opacity=".45" stroke-linecap="round"/>';
    g += '<path d="M' + (ex - 40) + ',' + (ey - 74 + tilt * 16) + ' L' + (ex + 40) + ',' + (ey - 74 - tilt * 16) + '" stroke="#1a120c" stroke-width="12" stroke-linecap="round"/>';
  }
  var m = { frown: "M-34,96 Q0,74 34,96", wobble: "M-38,96 q10,-10 19,0 t19,0 t19,0 t19,0", flat: "M-26,92 L26,92", smile: "M-36,86 Q0,116 36,86" }[o.mouth];
  if (m) g += '<path d="' + m + '" stroke="#1a120c" stroke-width="7" fill="none" stroke-linecap="round"/>';
  if (o.mouth === "o") g += '<ellipse cy="96" rx="16" ry="20" fill="#1a120c"/>';
  if (o.mouth === "grin") g += '<path d="M-50,80 Q0,124 50,80 Z" fill="#fff" stroke="#1a120c" stroke-width="6" stroke-linejoin="round"/>';
  g += '<ellipse cx="' + (-L[0] * 90) + '" cy="' + (-L[1] * 40 + 30) + '" rx="140" ry="150" fill="#000" opacity=".22" clip-path="url(#' + id + 'c)"/>';
  if (o.sweat) g += '<path d="M128,-70 q14,30 0,40 q-14,-10 0,-40Z" fill="#9fd8ff" stroke="#1a120c" stroke-width="3"/>';
  if (o.glow) g += '<ellipse cx="' + o.glow[0] + '" cy="' + o.glow[1] + '" rx="260" ry="220" fill="' + o.glow[2] + '" opacity=".3" clip-path="url(#' + id + 'c)"/>';
  return g;
}
// actor = body + several expressions stacked (crossfaded) + eyelids for blinks. Animate #id (breath) and #id-<exp>.
function actor(id, x, y, s, base, exps, first) {
  var m = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><g id="' + id + '">';
  Object.keys(exps).forEach(function (k) { m += '<g id="' + id + '-' + k + '" opacity="' + (k === first ? 1 : 0) + '">' + who(Object.assign({}, base, exps[k])) + '</g>'; });
  m += '<g id="' + id + '-lids" opacity="0">' + [-58, 58].map(function (ex) { return '<ellipse cx="' + ex + '" cy="-8" rx="46" ry="52" fill="#c4ae8c" stroke="#1a120c" stroke-width="5"/><path d="M' + (ex - 40) + ',4 Q' + ex + ',18 ' + (ex + 40) + ',4" stroke="#1a120c" stroke-width="6" fill="none"/>'; }).join("") + '</g>';
  return m + '</g></g>';
}
function ex(id, from, to, t) { tl.to("#" + id + "-" + from, { opacity: 0, duration: 0.22, ease: "sine.inOut" }, t); tl.to("#" + id + "-" + to, { opacity: 1, duration: 0.22, ease: "sine.inOut" }, t); }
function blink(id, t) { tl.set("#" + id + "-lids", { opacity: 1 }, t); tl.set("#" + id + "-lids", { opacity: 0 }, t + 0.11); }
function breathe(id, t0, t1) { var n = Math.max(1, Math.round((t1 - t0) / 1.4)); for (var i = 0; i < n; i++) tl.to("#" + id, { scaleY: i % 2 ? 1 : 1.018, scaleX: i % 2 ? 1 : 0.995, transformOrigin: "50% 100%", duration: (t1 - t0) / n, ease: "sine.inOut" }, t0 + i * (t1 - t0) / n); }
function react(id, t) { tl.fromTo("#" + id, { y: 0 }, { y: -26, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, t); }
// smooth scene change: old one drifts forward and dissolves, new one settles in; each scene pushes in slowly
function xf(from, to, t, life) {
  if (from) { tl.to(from, { opacity: 0, duration: 0.5, ease: "power2.inOut" }, t); tl.to(from + " > g", { scale: 1.12, svgOrigin: "540 960", duration: 0.5, ease: "power2.in" }, t); }
  tl.fromTo(to, { opacity: 0 }, { opacity: 1, duration: 0.5, ease: "power2.out", immediateRender: false }, t + 0.08);
  tl.fromTo(to + " > g", { scale: 0.94, svgOrigin: "540 960" }, { scale: 1.06, svgOrigin: "540 960", duration: life, ease: "none", immediateRender: false }, t + 0.08);
}
function txt(sel, html, t, until) { K.words(sel, html); K.title(tl, sel, t); if (until) tl.to(sel, { opacity: 0, duration: 0.2 }, until); }

