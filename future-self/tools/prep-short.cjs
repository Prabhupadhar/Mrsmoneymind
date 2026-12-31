// Builds one vertical Short (1080x1920) in shorts/: cuts the film voice, writes timing + index.html.
//   node tools/prep-short.cjs v1a|v1b|v2a|v2b|v3a|v3b|v4a|v4b|v5a|v5b|v6a|v6b|v7a|v7b|s01..s10    then: cd shorts && npx hyperframes render -o renders/<out>.mp4
// VO keeps the film's line numbers, so scenes use the same data-in="line,frac" as the film.
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const root = path.join(__dirname, '..'), dir = path.join(root, 'shorts');
const FF = process.env.FFMPEG || path.join(root, '..', 'little-wonder-woods', 'tools', 'ffmpeg', 'ffmpeg.exe');
const r = x => Math.round(x * 100) / 100;
const O = t => `<tspan style="fill:#ffb35c">${t}</tspan>`;

const SHORTS = {
  v1a: { film: 'film', out: 'v1-short1-robbing-someone', lines: [[0, 5]], head: ["You're robbing", O('someone you know.')],
         scenes: L => [['v1hook', 'v1a-hook', 0], ['v1reveal', 'v1a-reveal', L(3) - 0.05]] },
  v1b: { film: 'film', out: 'v1-short2-saving-is-charity', lines: [[16, 20]], head: ['Saving feels awful?', O("Here's why.")],
         scenes: L => [['v1charity', 'v1b-charity', 0]] },
  v2a: { film: 'v2-card-vs-cash/film', out: 'v2-short1-double-same-seats', lines: [[7, 15]], head: ['Pay by card,', 'pay ' + O('DOUBLE?')],
         scenes: L => [['s1auction', 'v2a-auction', 0], ['s1bids', 'v2a-bids', L(12) - 0.15]] },
  v2b: { film: 'v2-card-vs-cash/film', out: 'v2-short2-tap-doesnt-hurt', lines: [[0, 5], [21, 22]], head: ['Why tapping', 'your card ' + O("doesn't hurt")],
         scenes: L => [['s2tap', 'v2b-tap', 0], ['s2cash', 'v2b-cash', L(3) - 0.1], ['s2slip', 'v2b-slip', L(21) - 0.2]] },
  v3a: { film: 'v3-neighbor-lottery/film', out: 'v3-short1-neighbor-won', lines: [[0, 6], [14, 16]], head: ['Your neighbor won.', O('You went broke?')],
         scenes: L => [['v3ahook', 'v3a-hook', 0], ['v3acrack', 'v3a-crack', L(5) - 0.15], ['v3abars', 'v3a-bars', L(14) - 0.2]] },
  v3b: { film: 'v3-neighbor-lottery/film', out: 'v3-short2-neighbors-new-car', lines: [[18, 26]], head: ["Your neighbor's new car", 'costs ' + O('YOU')],
         scenes: L => [['v3bowned', 'v3b-owned', 0], ['v3bjoneses', 'v3b-joneses', L(23) - 0.2], ['v3bwindow', 'v3b-window', L(25) - 0.2]] },
  v4a: { film: 'v4-five-dollars/film', out: 'v4-short1-spend-five', lines: [[0, 2], [8, 14]], head: ['Spend $5 on someone.', O("Here's what happened.")],
         scenes: L => [['v4aask', 'v4a-ask', 0], ['v4aenv', 'v4a-envelope', L(8) - 0.2], ['v4alanes', 'v4a-lanes', L(10) - 0.2], ['v4aeve', 'v4a-evening', L(12) - 0.2]] },
  v4b: { film: 'v4-five-dollars/film', out: 'v4-short2-toddlers-know', lines: [[21, 25]], head: ['Toddlers already', O('know this')],
         scenes: L => [['v4btod', 'v4b-toddler', 0]] },
  // v5: hook readable in frame 0 (still: true = header shown at t 0 with a scale pulse, no fade-in)
  v5a: { film: 'v5-buy-time/film', out: 'v5-short1-neighbor-cleaner', lines: [[11, 14], [17, 19]], still: true, head: ['Neighbor pays a cleaner?', 'Lazy? ' + O('Data: happier.')],
         scenes: L => [['v5aneigh', 'v5a-neighbor', 0], ['v5asurvey', 'v5a-survey', L(12) - 0.2], ['v5ashield', 'v5a-shield', L(17) - 0.2]] },
  v5b: { film: 'v5-buy-time/film', out: 'v5-short2-laundry-or-cash', lines: [[30, 32], [34, 36]], still: true, head: ['1,070 moms.', O('Free laundry, or cash?')],
         scenes: L => [['v5bkenya', 'v5b-kenya', 0]] },
  // v6: own short voice scripts (hook spoken first), made by tools/vo-film.py from v6-fresh-start/short-a|b/script.json
  v6a: { film: 'v6-fresh-start/short-a', out: 'v6-short1-birthday-gym', lines: [[0, 7]], still: true, head: ['Birthdays = more gym.', O('Except one.')],
         scenes: L => [['v6abday', 'v6a-birthday', 0]] },
  v6b: { film: 'v6-fresh-start/short-b', out: 'v6-short2-new-year-145', lines: [[0, 5], [7, 7]], still: true, head: ['New year: goal contracts', O('up 145%')],
         scenes: L => [['v6bcontracts', 'v6b-contracts', 0]] },
  // v7: own short voice scripts (v7-your-stuff/short-a|b); scenes written by v7-your-stuff/tools/scenes.py
  v7a: { film: 'v7-your-stuff/short-a', out: 'v7-short1-mug-or-chocolate', lines: [[0, 6]], still: true, head: ['Mug or chocolate?', O('Whatever came first won.')],
         scenes: L => [['v7aswap', 'v7a-swap', 0]] },
  v7b: { film: 'v7-your-stuff/short-b', out: 'v7-short2-swap-your-gift', lines: [[0, 6]], still: true, head: ['Swap your free gift?', O('3 of 44 said yes.')],
         scenes: L => [['v7btrade', 'v7b-trade', 0]] },
  // standalone Shorts: voice made by tools/vo-film.py from shorts-src/<name>/script.json
  s01: { film: 'shorts-src/s01-ten-times', out: 's01-ten-times', lines: [[0, 4]], head: ['Ten on you.', O('One on others.')], scenes: L => [['s01', 's01-ten-times', 0]] },
  s02: { film: 'shorts-src/s02-twenty-or-five', out: 's02-twenty-or-five', lines: [[0, 5]], head: ['94 of 109', O('got this wrong.')], scenes: L => [['s02', 's02-twenty-or-five', 0]] },
  s03: { film: 'shorts-src/s03-see-yourself-at-70', out: 's03-see-yourself-at-70', lines: [[0, 5]], head: ['One photo.', O('Twice the savings?')], scenes: L => [['s03', 's03-see-yourself-at-70', 0]] },
  s04: { film: 'shorts-src/s04-same-pay-poorer', out: 's04-same-pay-poorer', lines: [[0, 4]], head: ["Your neighbor's raise", O('makes you sadder?')], scenes: L => [['s04', 's04-same-pay-poorer', 0]] },
  s05: { film: 'shorts-src/s05-card-cookies', out: 's05-card-cookies', lines: [[0, 4]], head: ['Your card is', O('buying you cookies.')], scenes: L => [['s05', 's05-card-cookies', 0]] },
  s06: { film: 'shorts-src/s06-bigger-bonus', out: 's06-bigger-bonus', lines: [[0, 5]], head: ['Bigger bonus.', O('Not happier.')], scenes: L => [['s06', 's06-bigger-bonus', 0]] },
  s07: { film: 'shorts-src/s07-two-percent', out: 's07-two-percent', lines: [[0, 5]], head: ['Free money. Only 2%', O('would buy this.')], scenes: L => [['s07', 's07-two-percent', 0]] },
  s08: { film: 'shorts-src/s08-millionaire-chores', out: 's08-millionaire-chores', lines: [[0, 5]], head: ['Millionaires. Still', O('doing their chores.')], scenes: L => [['s08', 's08-millionaire-chores', 0]] },
  s09: { film: 'shorts-src/s09-forty-dollars', out: 's09-forty-dollars', lines: [[0, 5]], head: ['$40. Two weekends.', O('One felt calmer.')], scenes: L => [['s09', 's09-forty-dollars', 0]] },
  s10: { film: 'shorts-src/s10-price-alarm', out: 's10-price-alarm', lines: [[0, 5]], head: ['Your brain has', O('a price alarm.')], scenes: L => [['s10', 's10-price-alarm', 0]] },
};
const S = SHORTS[process.argv[2]];
if (!S) throw new Error('usage: prep-short.cjs ' + Object.keys(SHORTS).join('|'));
S.title = S.out;
const filmDir = path.join(root, S.film);
const V = JSON.parse(fs.readFileSync(path.join(filmDir, 'assets', 'vo.json'), 'utf8'));

// cut and join voice segments; remap line times onto the short's clock
const lead = 0.3, gap = 0.35, tail = 2.0;
const VO = V.map(() => ({ start: -100, end: -99 }));
let t = lead; const parts = [];
for (const [a, b] of S.lines) {
  const from = V[a].start - 0.05, to = V[b].end + 0.1;
  for (let i = a; i <= b; i++) VO[i] = { start: r(V[i].start - from + t), end: r(V[i].end - from + t) };
  parts.push([from, to, t]); t += to - from + gap;
}
const total = r(t - gap + tail);
const L = (i, f = 0) => VO[i].start + (VO[i].end - VO[i].start) * f;
// concat: lead silence, segment, gap silence, segment, ..., tail silence (old ffmpeg: no amix normalize)
const sil = (d, n) => `aevalsrc=0:d=${d.toFixed(3)}:s=24000[s${n}]`;
const chain = ['[s0]'], defs = [sil(lead, 0)];
parts.forEach(([a, b], i) => {
  defs.push(`[0:a]atrim=${a.toFixed(3)}:${b.toFixed(3)},asetpts=PTS-STARTPTS[a${i}]`); chain.push(`[a${i}]`);
  defs.push(sil(i + 1 < parts.length ? gap : tail, i + 1)); chain.push(`[s${i + 1}]`);
});
const filt = defs.join(';') + ';' + chain.join('') + `concat=n=${chain.length}:v=0:a=1[out]`;
execFileSync(FF, ['-y', '-v', 'error', '-i', path.join(filmDir, 'assets', 'vo.wav'), '-filter_complex', filt, '-map', '[out]', path.join(dir, 'assets', 'vo.wav')]);

const scenes = S.scenes(L).map(([id, f, s]) => [id, f, r(s)]);
fs.writeFileSync(path.join(dir, 'assets', 'timing.js'),
  `window.VO = ${JSON.stringify(VO)};\nwindow.SCENES = ${JSON.stringify(Object.fromEntries(scenes.map(s => [s[0], s[2]])))};\n`);
const hosts = scenes.map(([id, f, s], i) => {
  const end = i + 1 < scenes.length ? scenes[i + 1][2] : total;
  return `      <div id="${id}" data-composition-id="${id}" data-composition-src="compositions/${f}.html"
        data-start="${s}" data-duration="${r(end - s)}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920"></div>`;
}).join('\n');
fs.writeFileSync(path.join(dir, 'index.html'), `<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <script src="assets/timing.js"></script>
    <script src="assets/rig.js"></script>
    <style>
      @font-face { font-family: "Hand"; src: url("assets/fonts/PatrickHand-Regular.ttf"); }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: #1a2b66; }
      #root { width: 100%; height: 100%; position: relative; }
      #head { position: absolute; inset: 0; z-index: 5; }
    </style>
  </head>
  <body>
    <!-- Short: ${S.title}. Generated by tools/prep-short.cjs: edit there. -->
    <div id="root" data-composition-id="main" data-start="0" data-duration="${total}" data-width="1080" data-height="1920">
${hosts}
      <svg id="head" class="clip" data-start="0" data-duration="${total}" data-track-index="3" viewBox="0 0 1080 1920">
        <text x="540" y="230" text-anchor="middle" style="font-family:Hand;font-size:104px;fill:#fff;stroke:#0d0f22;stroke-width:14px;paint-order:stroke;stroke-linejoin:round">${S.head[0]}</text>
        <text x="540" y="350" text-anchor="middle" style="font-family:Hand;font-size:104px;fill:#fff;stroke:#0d0f22;stroke-width:14px;paint-order:stroke;stroke-linejoin:round">${S.head[1]}</text>
        <text id="foot" x="540" y="1540" text-anchor="middle" style="font-family:Hand;font-size:60px;fill:#ffd2a6">full video on the channel</text>
      </svg>
      <audio id="vo" src="assets/vo.wav" data-start="0" data-volume="1" data-track-index="2"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {};
      const tl = gsap.timeline({ paused: true });
      ${S.still ? 'tl.fromTo("#head text:not(#foot)", { scale: 1.08, transformOrigin: "50% 50%" }, { scale: 1, transformOrigin: "50% 50%", duration: 0.5, stagger: 0.1, ease: "back.out(2)" }, 0);'
        : 'tl.fromTo("#head text:not(#foot)", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.35, stagger: 0.12, ease: "back.out(2)" }, 0);'}
      tl.fromTo("#foot", { opacity: 0 }, { opacity: 1, duration: 0.4 }, ${r(total - tail - 1.5)});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
`);
console.log(S.title, '\n' + scenes.map(s => s.join(' ')).join('\n'), '\ntotal', total);
