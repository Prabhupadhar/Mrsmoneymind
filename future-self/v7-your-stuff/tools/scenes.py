"""Writes the v7 scene files (film/compositions/*.html). Edit scenes here, then: python3 tools/scenes.py && node tools/prep.cjs"""
import os, json
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'film', 'compositions')
INK = '#0d0f22'

# ---- props (inline SVG, centred on 0,0) ----
def g(x, y, inner, s=1, r=0, attr=''):
    """static position outside, animated group inside (attr goes on the inner group)"""
    return f'<g transform="translate({x},{y}) rotate({r}) scale({s})"><g {attr}>{inner}</g></g>'
def mug(c='#ff8a2a', mark=''):
    return (f'<path class="rk" d="M70,-50 C150,-60 150,60 66,50" fill="none" stroke-width="34"/><path d="M70,-50 C150,-60 150,60 66,50" fill="none" stroke="{c}" stroke-width="16"/>'
            f'<path class="rk" d="M-80,-90 L80,-90 L72,84 Q70,100 52,100 L-52,100 Q-70,100 -72,84 Z" fill="{c}" stroke-width="10"/><ellipse class="rk" cx="0" cy="-90" rx="80" ry="18" fill="#7a3a12" stroke-width="8"/>{mark}')
def choc():
    s = '<rect class="rk" x="-90" y="-60" width="180" height="150" rx="10" fill="#6b3d22" stroke-width="10"/>'
    for i in range(6): s += f'<rect x="{-74+(i%3)*52}" y="{-48+(i//3)*44}" width="44" height="36" rx="5" fill="#8a5230"/>'
    return s + '<path class="rk" d="M-98,30 L98,30 L98,96 L-98,96 Z" fill="#ff5f6d" stroke-width="10"/><path d="M-60,64 L60,64" stroke="#fff" stroke-width="10" stroke-linecap="round"/>'
def bike(c='#4fb3a9'):
    w = lambda x: f'<circle class="rk" cx="{x}" cy="60" r="92" fill="none" stroke-width="22"/><circle cx="{x}" cy="60" r="92" fill="none" stroke="#c9d3ef" stroke-width="8"/><path d="M{x-90},60 h180 M{x},-30 v180 M{x-64},-4 l128,128 M{x+64},-4 l-128,128" stroke="#c9d3ef" stroke-width="3" opacity=".6"/>'
    f = 'M-170,60 L-70,-90 L90,-90 L0,60 Z M-70,-90 L0,60 M170,60 L84,-130'
    return w(-170) + w(170) + f'<path d="{f}" fill="none" stroke="{INK}" stroke-width="30" stroke-linejoin="round" stroke-linecap="round"/><path d="{f}" fill="none" stroke="{c}" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"/><path class="rk" d="M-84,-90 L-94,-128" stroke-width="14"/><path class="rk" d="M-136,-134 L-54,-134" stroke-width="22"/><path class="rk" d="M84,-130 L74,-168 L128,-176" fill="none" stroke-width="14"/><circle class="rk" cx="0" cy="60" r="20" fill="#ffd27a" stroke-width="8"/>'
def tag(txt, c='#ffd27a', w=230):
    return f'<path class="rk" d="M{-w/2-46},0 L{-w/2},-56 L{w/2},-56 Q{w/2+14},-56 {w/2+14},-42 L{w/2+14},42 Q{w/2+14},56 {w/2},56 L{-w/2},56 Z" fill="{c}" stroke-width="10"/><circle cx="{-w/2-8}" cy="0" r="11" fill="{INK}"/><text x="14" y="28" text-anchor="middle" style="font-family:Hand;font-size:84px;fill:{INK}">{txt}</text>'
def coin(r=60, t='$', c='#ffd27a'):
    return f'<circle class="rk" r="{r}" fill="{c}" stroke-width="10"/><circle r="{r*.74:.0f}" fill="none" stroke="#c98b2c" stroke-width="5"/><text y="{r*.36:.0f}" text-anchor="middle" style="font-family:Hand;font-size:{r*1.05:.0f}px;fill:{INK}">{t}</text>'
def bill():
    return '<rect class="rk" x="-110" y="-60" width="220" height="120" rx="10" fill="#7cc79a" stroke-width="10"/><circle r="36" fill="#cfeeda"/><text y="20" text-anchor="middle" style="font-family:Hand;font-size:58px;fill:#0d0f22">$</text>'
def pen():
    return '<path class="rk" d="M-90,-16 L70,-16 L108,0 L70,16 L-90,16 Z" fill="#8f7dff" stroke-width="9"/><path class="rk" d="M-60,-16 L0,-34" stroke-width="9"/>'
def house():
    return '<path class="rk" d="M-120,-10 L0,-110 L120,-10 L96,-10 L96,100 L-96,100 L-96,-10 Z" fill="#f7f3ea" stroke-width="10"/><rect class="rk" x="-24" y="30" width="48" height="70" fill="#c2477a" stroke-width="8"/>'
def heart(c='#ff5f6d'): return f'<path class="rk" d="M0,50 C-90,-10 -60,-80 0,-40 C60,-80 90,-10 0,50 Z" fill="{c}" stroke-width="8"/>'
def arrow(l=120, c='#c9d3ef', w=14): return f'<path d="M{-l/2},0 L{l/2},0 M{l/2-34},-30 L{l/2},0 L{l/2-34},30" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def stamp(t, w=560): return f'<rect x="{-w/2}" y="-64" width="{w}" height="128" rx="14" fill="none" stroke="#ff5f6d" stroke-width="12"/><text y="28" text-anchor="middle" style="font-family:Hand;font-size:84px;fill:#ff5f6d">{t}</text>'
def cross(s=110): return f'<path d="M{-s},{-s} L{s},{s} M{s},{-s} L{-s},{s}" stroke="#ff3b4a" stroke-width="22" stroke-linecap="round"/>'
def bubble(t, w=300, c='#f7f3ea', side=-1, fs=80):
    return f'<path class="rk" d="M{-w/2},-70 Q{-w/2},-90 {-w/2+20},-90 L{w/2-20},-90 Q{w/2},-90 {w/2},-70 L{w/2},40 Q{w/2},60 {w/2-20},60 L{side*w/4+30},60 L{side*w/4},112 L{side*w/4-30},60 L{-w/2+20},60 Q{-w/2},60 {-w/2},40 Z" fill="{c}" stroke-width="10"/><text y="14" text-anchor="middle" style="font-family:Hand;font-size:{fs}px;fill:{INK}">{t}</text>'
def pop(x, y, t, din, size=130, out='', fill=''):
    return f'<text class="pop" x="{x}" y="{y}" text-anchor="middle" style="font-size:{size}px{";fill:"+fill if fill else ""}" data-in="{din}"{f" data-out={chr(34)}{out}{chr(34)}" if out else ""}>{t}</text>'
def lab(x, y, t, din='', size=56, fill='', out='', anchor='middle'):
    return f'<text class="lab" x="{x}" y="{y}" text-anchor="{anchor}" style="font-size:{size}px{";fill:"+fill if fill else ""}"{f" data-in={chr(34)}{din}{chr(34)}" if din else ""}{f" data-out={chr(34)}{out}{chr(34)}" if out else ""}>{t}</text>'
def rig(kind, id, x, y, s, o, din=''):
    a = f'id="{id}w"' + (f' data-in="{din}"' if din else '')
    return f'<g transform="translate({x},{y}) scale({s})"><g {a}><g id="{id}b"><g data-rig="{kind}" data-p="{id}" data-o=\'{json.dumps(o)}\'></g></g></g></g>'
def box(id, body, din='', out=''):
    return f'<g id="{id}"' + (f' data-in="{din}"' if din else '') + (f' data-out="{out}"' if out else '') + f'>{body}</g>'
def head(x, y, c, cls=''): return f'<g transform="translate({x},{y})"><g class="{cls}"><path d="M-36,66 C-36,32 36,32 36,66 Z" fill="{c}"/><circle r="29" fill="#e9c4a6"/></g></g>'

def scene(name, p, art, js, w=1920, h=1080, out=OUT, dur=60):
    html = f'''<template>
  <style>
    @font-face {{ font-family: "Hand"; src: url("assets/fonts/PatrickHand-Regular.ttf"); }}
    #root {{ position: absolute; inset: 0; background: #1a2b66; overflow: hidden; }}
    #{p}-art {{ position: absolute; inset: 0; }}
    .rk {{ stroke: #0d0f22; stroke-linecap: round; stroke-linejoin: round; }}
    .pop {{ font-family: Hand; font-size: 150px; fill: #ffb35c; stroke: #0d0f22; stroke-width: 14px; paint-order: stroke; stroke-linejoin: round; }}
    .lab {{ font-family: Hand; font-size: 56px; fill: #f4f1ff; }}
  </style>
  <div id="root" data-composition-id="{name}" data-width="{w}" data-height="{h}">
    <svg id="{p}-art" class="clip" data-start="0" data-duration="{dur}" viewBox="0 0 {w} {h}" data-layout-allow-overflow>
      <defs><radialGradient id="{p}-bg" cx="0.5" cy="0.55" r="0.75"><stop offset="0" stop-color="#2a4a9f"/><stop offset="1" stop-color="#111c4c"/></radialGradient></defs>
      <rect width="{w}" height="{h}" fill="url(#{p}-bg)"/>
      {art}
    </svg>
  </div>
  <script>
    Rig.fill();
    const tl = gsap.timeline({{ paused: true }}), A = s => Rig.at(s, "{name}");
    Rig.run(tl, "{name}");
    const bob = (sel, t, n, d, amt) => tl.to(sel, {{ y: -(amt || 16), duration: d || 0.3, yoyo: true, repeat: n || 3, ease: "sine.inOut" }}, t);
    {js}
    window.__timelines["{name}"] = tl;
  </script>
</template>
'''
    open(os.path.join(out, name + '.html' if out == OUT else out_name(name)), 'w').write(html)
def out_name(n): return n
F = 'font-family:Hand'

def film():
    # ================= hook: lines 0-6
    a = box('hk-sale',
        rig('kid', 'hk', 370, 760, .56, dict(mouth='smile', brows='up', look=[50, -6])) +
        g(960, 640, bike(), 1.15, 0, 'id="hk-bike"') +
        g(960, 330, tag('for sale', '#f7f3ea', 300), 1, -4, 'id="hk-fs" data-out="2,0.02,pop"') +
        g(960, 330, tag('$200'), 1.25, -4, 'id="hk-tag" data-in="2,0.05,pop"') +
        rig('nb', 'hn', 1560, 760, .56, dict(mouth='smile', brows='up', look=[-60, 0]), '3,0.0,right') +
        g(1480, 330, bubble('$80?', 280, side=1), 1, 0, 'id="hk-off" data-in="3,0.72,pop"') +
        lab(960, 1010, 'just an example', '2,0.4,fade', 42, '#c9d3ef'), out='5,0.02')
    a += box('hk-both',
        rig('kid', 'hk2', 470, 760, .56, dict(mouth='flat', brows='flat', look=[50, -10])) + rig('nb', 'hn2', 1450, 760, .56, dict(mouth='flat', brows='flat', look=[-50, -10])) +
        g(640, 330, bubble('$200', 300), 1, 0, 'data-in="5,0.1,pop"') + g(1280, 330, bubble('$80', 280, side=1), 1, 0, 'data-in="5,0.25,pop"') +
        pop(960, 700, 'both honest?', '5,0.6,pop', 100), '5,0.0,fade', '6,0.02')
    a += box('hk-m', '<circle cx="960" cy="540" r="330" fill="#ffd27a" opacity="0.18" id="hk-glow"/>' + g(960, 560, mug(), 2.1, 0, 'id="hk-mug"') +
        g(1330, 330, tag('free', '#7cf0a8', 200), 1.1, 8, 'data-in="6,0.72,pop"'), '6,0.0,fade')
    scene('hook', 'hk', a, '''
    tl.fromTo("#hkb", { y: 40 }, { y: 0, duration: 0.6, ease: "expo.out" }, 0);
    tl.fromTo("#hk-bike", { x: -30 }, { x: 0, duration: 0.7, ease: "expo.out" }, 0);
    Rig.blinks(tl, "hk", 0, 13); Rig.blinks(tl, "hn", A("3,0"), 13, 0.5);
    tl.to("#hk-fs", { rotation: 5, svgOrigin: "0 -56", duration: 0.45, yoyo: true, repeat: 7, ease: "sine.inOut" }, 0.2);
    Rig.look(tl, "hk", 60, -50, A("1,0.6")); Rig.mouth(tl, "hk", "smile", "grin", A("2,0.0"));
    bob("#hkb", A("2,0.05"), 5, 0.22); bob("#hk-bike", A("2,0.5"), 3, 0.25, 12);
    Rig.look(tl, "hn", -90, 20, A("3,0.2")); Rig.look(tl, "hk", 90, -20, A("3,0.1"));
    Rig.mouth(tl, "hk", "grin", "o", A("3,0.85")); Rig.widen(tl, "hk", A("3,0.85"));
    Rig.mouth(tl, "hk", "o", "flat", A("4,0.05")); Rig.brows(tl, "hk", "mad", A("4,0.05"));
    tl.to("#hkb", { x: 10, duration: 0.06, yoyo: true, repeat: 9 }, A("4,0.1"));
    Rig.mouth(tl, "hn", "smile", "o", A("4,0.5")); Rig.brows(tl, "hn", "worry", A("4,0.5"));
    Rig.blinks(tl, "hk2", A("5,0"), A("6,0")); Rig.blinks(tl, "hn2", A("5,0"), A("6,0"), 0.4);
    Rig.brows(tl, "hk2", "up", A("5,0.6")); Rig.brows(tl, "hn2", "up", A("5,0.6"));
    Rig.look(tl, "hk2", 90, 0, A("5,0.65")); Rig.look(tl, "hn2", -90, 0, A("5,0.65"));
    tl.fromTo("#hk-mug", { scale: 0.4, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.6, ease: "back.out(1.7)" }, A("6,0.05"));
    tl.to("#hk-mug", { rotation: 5, svgOrigin: "0 100", duration: 0.5, yoyo: true, repeat: 5, ease: "sine.inOut" }, A("6,0.35"));
    tl.fromTo("#hk-glow", { scale: 0.8, transformOrigin: "50% 50%" }, { scale: 1.12, duration: 1.2, yoyo: true, repeat: 3, ease: "sine.inOut" }, A("6,0.0"));''')

    # ================= mug market: lines 8-15
    a = box('mg-box',
        ''.join(g(620 + i * 150, 480 - (i % 2) * 40, mug(['#ff8a2a', '#8f7dff', '#4fb3a9', '#ff8fb1'][i]), .9, (i - 1.5) * 7, f'class="mg-m"') for i in range(4)) +
        g(845, 720, '<path class="rk" d="M-380,-120 L380,-120 L340,160 L-340,160 Z" fill="#c9a27a" stroke-width="12"/><text y="55" text-anchor="middle" style="' + F + ';font-size:110px;fill:#0d0f22">mugs</text>') +
        pop(1500, 430, '1990', '8,0.0,pop', 170) + lab(1500, 540, 'Kahneman, Knetsch', '8,0.3,fade', 52) + lab(1500, 605, '&amp; Thaler', '8,0.3,fade', 52), out='9,0.0')
    cls = ''
    for i in range(44):
        x, y = 200 + (i % 11) * 128, 250 + (i // 11) * 190
        own = i % 2 == 0
        cls += head(x, y, '#e3a63a' if own else '#7a86b8', 'mg-own' if own else 'mg-buy')
        if own: cls += g(x + 40, y + 36, mug(), .34, 0, 'class="mg-mini"')
        else: cls += g(x + 40, y + 36, coin(60), .42, 0, 'class="mg-coin" opacity="0"')
    a += box('mg-class', '<g>' + cls + '</g>' + lab(1730, 330, '44 students', '9,0.1,fade', 52) + g(1720, 480, mug(), .9, 0, 'data-in="9,0.4,pop"') +
        g(1720, 640, tag('$6', '#ffd27a', 120), .8, 0, 'data-in="9,0.75,pop"') + lab(1720, 800, 'or buy one,', '10,0.45,fade', 52, '#ffd27a') + lab(1720, 865, 'own money', '10,0.6,fade', 52, '#ffd27a'), '9,0.0,fade', '11,0.0')
    def form(title, q, n, o1, o2, id, ticks):
        s = f'<rect class="rk" x="-330" y="-380" width="660" height="760" rx="18" fill="#f7f3ea" stroke-width="12"/><text y="-290" text-anchor="middle" style="{F};font-size:76px;fill:#0d0f22">{title}</text><text x="70" y="-215" text-anchor="middle" style="{F};font-size:44px;fill:#7a809c">{o1}</text><text x="235" y="-215" text-anchor="middle" style="{F};font-size:44px;fill:#7a809c">{o2}</text>'
        for k, pr in enumerate(['$8', '$6', '$4', '$2']):
            y = -140 + k * 130; t = ticks[k]
            s += f'<text x="-270" y="{y+22}" style="{F};font-size:60px;fill:#0d0f22">at {pr}</text>'
            for j, x in enumerate((70, 235)): s += f'<rect x="{x-32}" y="{y-34}" width="64" height="64" rx="8" fill="#fff" stroke="#7a809c" stroke-width="6"/>'
            x = (70, 235)[t]; s += f'<path class="{id}" d="M{x-22},{y-24} L{x+22},{y+20} M{x+22},{y-24} L{x-22},{y+20}" stroke="#2a4a9f" stroke-width="12" stroke-linecap="round"/>'
        return s
    a += box('mg-form', g(620, 540, form('owner', '', 0, 'sell', 'keep', 'mg-x1', [0, 0, 1, 1]), 1, -2, 'id="mg-f1"') + g(1330, 540, form('buyer', '', 0, 'buy', 'no', 'mg-x2', [1, 1, 1, 0]), 1, 2, 'data-in="11,0.58,right"') +
        lab(960, 1045, 'example answers', '11,0.7,fade', 42, '#c9d3ef'), '11,0.0,fade', '12,0.0')
    ms = ''.join(g(330 + (i % 11) * 126, 330 + (i // 11) * 210, mug('#ff8a2a'), .5, 0, f'class="{"mg-mv" if i % 2 else "mg-st"}"') for i in range(22))
    a += box('mg-half', ms + pop(960, 860, 'about half should trade', '12,0.62,pop', 120) + lab(960, 200, '22 mugs, handed out by seat', '12,0.05,fade', 62), '12,0.0,fade', '13,0.0')
    bars = '<path d="M260,880 L1660,880" stroke="#c9d3ef" stroke-width="8" stroke-linecap="round"/>'
    for k, (v, l, t) in enumerate([(11, 'expected', '13,0.05'), (4, 'round 1', '13,0.42'), (1, 'round 2', '13,0.6'), (2, 'round 3', '13,0.74'), (2, 'round 4', '13,0.88')]):
        x = 400 + k * 280; hh = v * 56
        bars += f'<rect class="rk" x="{x-90}" y="{880-hh}" width="180" height="{hh}" rx="10" fill="{"#7a86b8" if not k else "#ff8a2a"}" stroke-width="8" data-in="{t},grow"/>' + lab(x, 955, l, t + ',fade', 54) + pop(x, 880 - hh - 26, str(v), t + ',pop', 110, fill='#f4f1ff' if not k else '')
    a += box('mg-bars', bars + lab(1190, 250, 'mugs traded', '13,0.3,fade', 76), '13,0.0,fade', '14,0.0')
    a += box('mg-price', g(960, 560, mug(), 1.6, 0, 'id="mg-same"') + rig('kid', 'mo', 380, 800, .46, dict(mouth='smile', brows='up', look=[60, -10], shirt='#e3a63a')) + rig('kid', 'mb', 1540, 800, .46, dict(mouth='flat', brows='flat', look=[-60, -10], shirt='#7a86b8')) +
        g(380, 420, tag('$5.25'), 1.2, -4, 'data-in="14,0.2,pop"') + g(1540, 420, tag('$2.75', '#c9d3ef'), 1.2, 4, 'data-in="14,0.6,pop"') + lab(1540, 290, 'or less', '14,0.74,fade', 60, '#c9d3ef') +
        lab(380, 290, 'typical owner', '14,0.05,fade', 56) + pop(960, 900, 'same mug', '14,0.86,pop', 120), '14,0.0,fade', '15,0.0')
    y = lambda v: 860 - v * 105
    xs = [560, 840, 1120, 1400]; se = [5.25] * 4; bu = [2.75, 2.25, 2.25, 2.25]
    ln = '<path d="M420,860 L1540,860" stroke="#c9d3ef" stroke-width="8" stroke-linecap="round"/>'
    ln += ''.join(lab(x, 940, f'round {i+1}', '', 48) for i, x in enumerate(xs))
    for vals, c, n in ((se, '#ff8a2a', 'owners'), (bu, '#9fb2ea', 'buyers')):
        ln += f'<path d="M' + ' L'.join(f'{x},{y(v):.0f}' for x, v in zip(xs, vals)) + f'" fill="none" stroke="{c}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" data-in="15,0.05,draw" data-len="900"/>'
        ln += ''.join(f'<circle class="rk mg-dot" cx="{x}" cy="{y(v):.0f}" r="18" fill="{c}" stroke-width="7"/>' for x, v in zip(xs, vals)) + lab(1470, y(vals[-1]) + 18, f'{n} ${vals[-1]:.2f}', '15,0.2,fade', 54, c, anchor='start')
    a += box('mg-gap', ln + pop(980, 200, 'still a gap', '15,0.6,pop', 120), '15,0.0,fade')
    scene('mug', 'mg', a, '''
    tl.fromTo(".mg-m", { y: 160 }, { y: 0, duration: 0.5, stagger: 0.1, ease: "back.out(1.8)" }, 0);
    tl.to(".mg-m", { y: -22, duration: 0.35, yoyo: true, repeat: 5, stagger: 0.08, ease: "sine.inOut" }, 1);
    tl.fromTo(".mg-own, .mg-buy", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.25, stagger: 0.015 }, A("9,0.0"));
    tl.fromTo(".mg-mini", { opacity: 0, y: -60 }, { opacity: 1, y: 0, duration: 0.35, stagger: 0.05, ease: "bounce.out" }, A("9,0.25"));
    tl.to(".mg-own", { opacity: 0.45, duration: 0.3 }, A("10,0.05")); tl.to(".mg-mini", { opacity: 0.45, duration: 0.3 }, A("10,0.05"));
    tl.to(".mg-buy", { y: -10, duration: 0.2, yoyo: true, repeat: 3, stagger: 0.02 }, A("10,0.1"));
    tl.to(".mg-coin", { opacity: 1, duration: 0.2, stagger: 0.03 }, A("10,0.5"));
    tl.fromTo("#mg-f1", { x: -300, opacity: 0 }, { x: 0, opacity: 1, duration: 0.45, ease: "expo.out" }, A("11,0.02"));
    tl.fromTo(".mg-x1", { opacity: 0 }, { opacity: 1, duration: 0.1, stagger: 0.22 }, A("11,0.38"));
    tl.fromTo(".mg-x2", { opacity: 0 }, { opacity: 1, duration: 0.1, stagger: 0.22 }, A("11,0.75"));
    tl.fromTo(".mg-st, .mg-mv", { scale: 0, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.25, stagger: 0.02, ease: "back.out(2)" }, A("12,0.02"));
    tl.to(".mg-mv", { y: -46, duration: 0.3, stagger: 0.04, ease: "back.out(2)" }, A("12,0.6")); tl.to(".mg-st", { opacity: 0.4, duration: 0.3 }, A("12,0.6"));
    Rig.blinks(tl, "mo", A("14,0"), A("15,0")); Rig.blinks(tl, "mb", A("14,0"), A("15,0"), 0.5);
    Rig.mouth(tl, "mo", "smile", "grin", A("14,0.2")); Rig.brows(tl, "mb", "up", A("14,0.5"));
    Rig.mouth(tl, "mo", "grin", "o", A("14,0.65")); bob("#mob", A("14,0.2"), 3, 0.2); bob("#mbb", A("14,0.6"), 3, 0.2);
    tl.to("#mg-same", { rotation: 6, svgOrigin: "0 100", duration: 0.45, yoyo: true, repeat: 9, ease: "sine.inOut" }, A("14,0.1"));
    tl.fromTo(".mg-dot", { scale: 0, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.25, stagger: 0.08, ease: "back.out(2)" }, A("15,0.05"));''')

    # ================= three groups: lines 16-23
    a = box('th-who', rig('kid', 't1', 560, 700, .62, dict(mouth='flat', brows='mad', look=[70, 0])) + rig('nb', 't2', 1360, 700, .62, dict(mouth='flat', brows='mad', look=[-70, 0])) +
        lab(560, 330, 'seller', '16,0.5,fade', 80) + lab(1360, 330, 'buyer', '16,0.72,fade', 80) + pop(960, 480, '?', '16,0.3,pop', 260), out='17,0.0')
    cols = [(400, 'sellers', '#e3a63a'), (960, 'choosers', '#4fb3a9'), (1520, 'buyers', '#7a86b8')]
    b = pop(960, 170, '77 students', '17,0.4,pop', 120, '18,0.0,pop')
    for i, (x, n, c) in enumerate(cols):
        b += f'<g data-in="17,{.55+.1*i:.2f},up"><rect class="rk" x="{x-240}" y="240" width="480" height="680" rx="30" fill="#22397f" stroke-width="10"/><text x="{x}" y="330" text-anchor="middle" style="{F};font-size:76px;fill:{c}" class="th-n{i}">{n}</text>' + ''.join(head(x - 150 + (k % 4) * 100, 430 + (k // 4) * 120, c, f'th-h{i}') for k in range(8)) + '</g>'
    b += g(400, 780, mug(), 1, 0, 'id="th-sm" data-in="18,0.15,pop"') + g(1520, 780, bill(), 1.2, 0, 'data-in="18,0.7,pop"')
    b += g(815, 785, mug('#ff8a2a'), .72, 0, 'id="th-cm" data-in="19,0.68,pop"') + lab(955, 800, 'or', '19,0.8,fade', 56) + g(1095, 780, bill(), .8, 0, 'data-in="19,0.86,pop"')
    b += '<path d="M400,940 C400,1000 960,1000 960,940" fill="none" stroke="#ffb35c" stroke-width="12" stroke-linecap="round" data-in="20,0.25,draw" data-len="800"/>' + pop(680, 1062, 'same choice', '20,0.4,pop', 78)
    a += box('th-cols', b, '17,0.0,fade', '21,0.0')
    b = '<path d="M330,900 L1590,900" stroke="#c9d3ef" stroke-width="8" stroke-linecap="round"/>'
    for x, v, n, t, c in ((530, 2.87, 'buyers', '21,0.1', '#7a86b8'), (960, 3.12, 'choosers', '21,0.6', '#4fb3a9'), (1390, 7.12, 'sellers', '22,0.1', '#ff8a2a')):
        hh = v * 82
        b += f'<rect class="rk" x="{x-130}" y="{900-hh:.0f}" width="260" height="{hh:.0f}" rx="12" fill="{c}" stroke-width="10" data-in="{t},grow"/>' + lab(x, 980, n, t + ',fade', 64) + pop(x, f'{900-hh-32:.0f}', f'${v:.2f}', (t.split(",")[0] + ',' + ('0.35' if n != 'choosers' else '0.8')) + ',pop', 110 if v < 7 else 150)
    b += rig('kid', 't3', 180, 960, .34, dict(mouth='flat', brows='flat', look=[60, -30])) + lab(700, 190, 'typical price for the mug', '21,0.0,fade', 60)
    a += box('th-bars', b, '21,0.0,fade', '23,0.0')
    a += box('th-hug', rig('kid', 't4', 960, 640, .78, dict(mouth='flat', brows='mad', look=[0, 40])) + g(960, 900, mug(), 1.5, 0, 'id="th-hm"') +
        '<path class="rk" d="M700,1080 C640,900 800,830 930,900" fill="none" stroke-width="92"/><path d="M700,1080 C640,900 800,830 930,900" fill="none" stroke="#e3a63a" stroke-width="72" stroke-linecap="round"/><path class="rk" d="M1220,1080 C1280,900 1120,850 1000,930" fill="none" stroke-width="92"/><path d="M1220,1080 C1280,900 1120,850 1000,930" fill="none" stroke="#e3a63a" stroke-width="72" stroke-linecap="round"/>'
        '<circle class="rk" cx="930" cy="902" r="40" fill="#f4d2b6" stroke-width="9"/><circle class="rk" cx="1000" cy="932" r="40" fill="#f4d2b6" stroke-width="9"/>' + pop(1530, 420, 'mine.', '23,0.6,pop', 190), '23,0.0,fade')
    scene('three', 'th', a, '''
    Rig.blinks(tl, "t1", 0, A("17,0")); Rig.blinks(tl, "t2", 0, A("17,0"), 0.4);
    tl.fromTo("#t1b", { x: -80 }, { x: 0, duration: 0.5, ease: "expo.out" }, 0); tl.fromTo("#t2b", { x: 80 }, { x: 0, duration: 0.5, ease: "expo.out" }, 0);
    bob("#t1b", A("16,0.5"), 1, 0.18); bob("#t2b", A("16,0.75"), 1, 0.18);
    [0, 2, 1].forEach((n, i) => tl.to(".th-h" + n, { y: -14, duration: 0.25, yoyo: true, repeat: i === 2 ? 13 : 5, stagger: 0.06, ease: "sine.inOut" }, A(["18,0.05", "18,0.6", "19,0.0"][i])));
    bob("#th-sm", A("18,0.4"), 5, 0.3); bob("#th-cm", A("19,0.9"), 3, 0.3);
    tl.to(".th-n2", { opacity: 0.4, duration: 0.3 }, A("20,0.2"));
    bob("#th-sm", A("20,0.45"), 9, 0.3, 14); bob("#th-cm", A("20,0.45"), 9, 0.3, 14);
    Rig.blinks(tl, "t3", A("21,0"), A("23,0")); Rig.mouth(tl, "t3", "flat", "o", A("22,0.3")); Rig.brows(tl, "t3", "up", A("22,0.2")); Rig.widen(tl, "t3", A("22,0.3"));
    bob("#t3b", A("22,0.3"), 3, 0.18, 40);
    Rig.blinks(tl, "t4", A("23,0"), A("23,1") + 2); Rig.look(tl, "t4", -50, 10, A("23,0.35")); Rig.look(tl, "t4", 50, 10, A("23,0.55")); 
    tl.to("#t4b", { rotation: 4, svgOrigin: "0 500", duration: 0.4, yoyo: true, repeat: 5, ease: "sine.inOut" }, A("23,0.1"));''')

    # ================= mug or chocolate: lines 24-28
    a = box('sw-money', g(620, 520, mug(), 1.6) + g(1300, 520, coin(150), 1, 0, 'id="sw-coin"') + g(1300, 520, cross(150), 1, 0, 'id="sw-cr" opacity="0"') + rig('kid', 's1', 960, 930, .42, dict(mouth='flat', brows='up', look=[40, -50])) + pop(1300, 260, 'no money', '24,0.72,pop', 120), out='25,0.0')
    rows = lab(960, 130, 'who went for the mug?', '25,0.0,fade', 66)
    for i, (n, v, t, vt, first) in enumerate((('mug first', 89, '25,0.02', '25,0.72', mug()), ('chocolate first', 10, '26,0.02', '26,0.6', choc()), ('free pick', 56, '27,0.02', '27,0.5', None))):
        yy = 290 + i * 230
        rows += f'<g data-in="{t},left">' + (g(230, yy - 10, first, .85, 0, f'id="sw-i{i}"') if first else g(190, yy - 6, mug(), .6) + g(300, yy - 6, choc(), .6)) + lab(230, yy + 124, n, '', 46) + '</g>'
        rows += f'<rect class="rk" x="440" y="{yy-62}" width="1000" height="124" rx="16" fill="#6b3d22" stroke-width="10" data-in="{t},fade"/><rect class="rk" x="440" y="{yy-62}" width="{v*10}" height="124" rx="16" fill="#ff8a2a" stroke-width="10" data-in="{vt},growx"/>' + pop(1620, yy + 44, f'{v}%', vt.split(',')[0] + f',{float(vt.split(",")[1])+.06:.2f},pop', 130)
    a += box('sw-rows', rows + lab(520, 960, 'orange: took the mug', '25,0.8,fade', 46, '#ffb35c') + lab(1190, 960, 'brown: took the chocolate', '25,0.8,fade', 46, '#d29a72'), '25,0.0,fade', '28,0.0')
    a += box('sw-first', rig('kid', 's2', 560, 760, .54, dict(mouth='grin', brows='up', look=[0, 60], shirt='#4fb3a9')) + rig('kid', 's3', 1360, 760, .54, dict(mouth='grin', brows='up', look=[0, 60], shirt='#c2477a')) + g(560, 960, mug(), 1.1, 0, 'id="sw-m2"') + g(1360, 960, choc(), 1.15, 0, 'id="sw-c2"') + pop(960, 300, 'first one wins', '28,0.55,pop', 150), '28,0.0,fade')
    scene('swap', 'sw', a, '''
    tl.fromTo("#sw-coin", { rotation: -40, svgOrigin: "0 0" }, { rotation: 0, duration: 0.8, ease: "back.out(1.5)" }, 0);
    bob("#s1b", 0.3, 5, 0.3); Rig.blinks(tl, "s1", 0, A("25,0")); Rig.brows(tl, "s1", "flat", A("24,0.3")); Rig.mouth(tl, "s1", "flat", "smile", A("24,0.7"));
    tl.to("#sw-cr", { opacity: 1, duration: 0.12 }, A("24,0.72")); tl.to("#sw-coin", { opacity: 0.45, duration: 0.3 }, A("24,0.75"));
    bob("#sw-i0", A("25,0.12"), 13, 0.3, 18); bob("#sw-i1", A("26,0.1"), 9, 0.3, 18);
    Rig.blinks(tl, "s2", A("28,0"), A("28,1") + 2); Rig.blinks(tl, "s3", A("28,0"), A("28,1") + 2, 0.5);
    bob("#s2b", A("28,0.1"), 5, 0.25); bob("#s3b", A("28,0.2"), 5, 0.25); bob("#sw-m2", A("28,0.1"), 5, 0.25, 20); bob("#sw-c2", A("28,0.2"), 5, 0.25, 20);
    Rig.look(tl, "s2", 80, 0, A("28,0.6")); Rig.look(tl, "s3", -80, 0, A("28,0.6"));''')

    # ================= why: lines 29-32
    pan = lambda x, c: f'<path d="M{x},0 L{x-110},190 M{x},0 L{x+110},190" stroke="#c9d3ef" stroke-width="7"/><path class="rk" d="M{x-150},190 L{x+150},190 Q{x+110},270 {x},270 Q{x-110},270 {x-150},190 Z" fill="{c}" stroke-width="10"/>'
    a = box('ls-scale', '<path class="rk" d="M960,330 L960,880 M800,890 L1120,890" stroke-width="30"/><path d="M960,330 L960,880 M800,890 L1120,890" stroke="#c9d3ef" stroke-width="12" stroke-linecap="round"/>' +
        g(960, 340, '<path class="rk" d="M-430,0 L430,0" stroke-width="30"/><path d="M-430,0 L430,0" stroke="#c9d3ef" stroke-width="12" stroke-linecap="round"/>', 1, 0, 'id="ls-beam"') +
        g(530, 340, pan(0, '#ff5f6d') + g(0, 110, mug(), .75) + lab(0, 350, 'giving it up', '29,0.55,fade', 60), 1, 0, 'id="ls-l"') +
        g(1390, 340, pan(0, '#7cf0a8') + g(0, 110, mug(), .75) + lab(0, 350, 'getting it', '29,0.82,fade', 60), 1, 0, 'id="ls-r"') + g(960, 330, coin(34, ''), 1) + pop(960, 180, 'loss aversion', '29,0.36,pop', 130), out='30,0.0')
    a += box('ls-bike', g(960, 640, bike(), 1.1, 0, 'id="ls-bk"') + rig('nb', 'l2', 1560, 760, .54, dict(mouth='smile', brows='up', look=[-60, 0])) + rig('kid', 'l1', 360, 760, .54, dict(mouth='worry', brows='worry', look=[60, 0])) +
        pop(1520, 330, 'nice extra', '30,0.3,pop', 110, fill='#7cf0a8') + pop(400, 330, 'a loss', '30,0.78,pop', 130, fill='#ff5f6d'), '30,0.0,fade', '31,0.0')
    a += box('ls-inst', '<circle cx="960" cy="560" r="300" fill="#ffd27a" opacity="0.16" id="ls-gl"/>' + g(960, 580, mug(), 2, 0, 'id="ls-mg"') + g(960, 590, heart(), 1.1, 0, 'id="ls-ht" data-in="31,0.72,pop"') +
        g(430, 500, '<circle class="rk" r="130" fill="#f7f3ea" stroke-width="14"/><path class="rk" d="M-24,-160 L24,-160 M0,-160 L0,-130" stroke-width="18"/><path class="rk" id="ls-hand" d="M0,0 L0,-90" stroke-width="14"/><circle r="12" fill="#0d0f22"/>', 1, 0, 'data-in="31,0.02,pop"') + pop(430, 790, 'instant', '31,0.12,pop', 120) +
        g(1480, 500, '<rect class="rk" x="-160" y="-120" width="320" height="230" rx="14" fill="#f7f3ea" stroke-width="10"/><rect x="-136" y="-96" width="272" height="150" fill="#9fb2ea"/><circle cx="-40" cy="-10" r="34" fill="#e9c4a6"/><circle cx="50" cy="-10" r="34" fill="#e9c4a6"/>', 1, 6, 'id="ls-ph" data-in="31,0.3,pop"') + lab(1480, 700, 'years of memories', '31,0.32,fade', 52) + g(1480, 500, cross(130), 1, 0, 'data-in="31,0.5,pop"'), '31,0.0,fade', '32,0.0')
    tk = ''.join(g(500 + i * 185, 420, coin(72, 'T', '#9fe3ff'), 1, 0, 'class="ls-tk"') for i in range(6))
    a += box('ls-tok', tk + f'<rect class="rk" x="560" y="620" width="340" height="110" rx="14" fill="#ff8a2a" stroke-width="10" data-in="32,0.4,growx"/><rect class="rk" x="560" y="770" width="340" height="110" rx="14" fill="#7a86b8" stroke-width="10" data-in="32,0.44,growx"/>' + lab(530, 695, 'sell for', '32,0.4,fade', 56, anchor='end') + lab(530, 845, 'buy for', '32,0.44,fade', 56, anchor='end') +
        pop(1190, 780, 'no gap', '32,0.55,pop', 140) + lab(960, 250, 'tokens with a fixed cash value', '32,0.05,fade', 64) + rig('kid', 'l3', 1620, 900, .46, dict(mouth='flat', brows='flat', look=[-70, -50])), '32,0.0,fade')
    scene('loss', 'ls', a, '''
    const tip = (d, t, dur) => { tl.to("#ls-beam", { rotation: -d, svgOrigin: "0 0", duration: dur, ease: "back.out(1.6)" }, t); tl.to("#ls-l", { y: 430 * Math.sin(d * Math.PI / 180), duration: dur, ease: "back.out(1.6)" }, t); tl.to("#ls-r", { y: -430 * Math.sin(d * Math.PI / 180), duration: dur, ease: "back.out(1.6)" }, t); };
    tip(3, 0.1, 0.6); tip(-3, 0.9, 0.7); tip(0, 1.7, 0.6); tip(15, A("29,0.6"), 0.9);
    Rig.blinks(tl, "l1", A("30,0"), A("31,0")); Rig.blinks(tl, "l2", A("30,0"), A("31,0"), 0.5);
    Rig.mouth(tl, "l2", "smile", "grin", A("30,0.3")); bob("#l2b", A("30,0.3"), 3, 0.2);
    tl.to("#ls-bk", { x: 60, duration: 0.8, ease: "power2.inOut" }, A("30,0.15")); tl.to("#ls-bk", { x: -90, duration: 0.6, ease: "back.out(1.6)" }, A("30,0.65"));
    Rig.mouth(tl, "l1", "worry", "sad", A("30,0.75")); tl.to("#l1b", { x: 10, duration: 0.06, yoyo: true, repeat: 9 }, A("30,0.78"));
    tl.to("#ls-hand", { rotation: 720, svgOrigin: "0 0", duration: 5, ease: "none" }, A("31,0.05"));
    tl.to("#ls-ph", { rotation: 6, svgOrigin: "0 0", duration: 0.4, yoyo: true, repeat: 5, ease: "sine.inOut" }, A("31,0.32"));
    tl.fromTo("#ls-gl", { scale: 0.85, transformOrigin: "50% 50%" }, { scale: 1.15, duration: 1, yoyo: true, repeat: 6, ease: "sine.inOut" }, A("31,0"));
    tl.to("#ls-mg", { rotation: 4, svgOrigin: "0 100", duration: 0.6, yoyo: true, repeat: 9, ease: "sine.inOut" }, A("31,0.05"));
    tl.fromTo(".ls-tk", { scale: 0, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, stagger: 0.09, ease: "back.out(2)" }, A("32,0.03"));
    tl.to(".ls-tk", { y: -26, duration: 0.3, yoyo: true, repeat: 7, stagger: 0.08, ease: "sine.inOut" }, A("32,0.3"));
    Rig.blinks(tl, "l3", A("32,0"), A("32,1") + 1); tl.to("#l3b", { rotation: -7, svgOrigin: "0 500", duration: 0.35, yoyo: true, repeat: 3 }, A("32,0.7")); Rig.brows(tl, "l3", "up", A("32,0.7"));''')

    # ================= fact check: lines 34-40
    a = box('fk-what', ''.join(g(x, 380, p, s, 0, f'data-in="34,{t},pop"') for x, p, s, t in ((380, mug(), 1.2, .25), (780, pen(), 1.4, .4), (1120, choc(), 1.2, .52))) + lab(760, 600, 'mostly students', '34,0.05,fade', 66) +
        g(1370, 780, house(), 1.3, 0, 'data-in="34,0.68,pop"') + g(1720, 790, bike(), .55, 0, 'data-in="34,0.85,pop"') + g(1370, 780, cross(120), 1, 0, 'data-in="34,0.76,pop"') + g(1720, 790, cross(100), 1, 0, 'data-in="34,0.92,pop"') +
        rig('kid', 'f1', 340, 900, .46, dict(mouth='flat', brows='flat', look=[60, -40])), out='35,0.0')
    a += box('fk-exp', g(960, 420, '<rect class="rk" x="-520" y="-150" width="1040" height="300" rx="24" fill="#f7f3ea" stroke-width="12"/><text y="-30" text-anchor="middle" style="' + F + ';font-size:70px;fill:#7a809c">1990 paper:</text><text y="70" text-anchor="middle" style="' + F + ';font-size:84px;fill:#0d0f22">experience won’t fix it</text>', 1, 0, 'id="fk-card"') + g(1240, 700, stamp('challenged', 520), 1, -8, 'data-in="35,0.72,pop"') + rig('kid', 'f2', 420, 900, .46, dict(mouth='o', brows='up', look=[50, -60])), '35,0.0,fade', '36,0.0')
    tick = '<path class="rk" d="M-170,-90 L170,-90 L170,-30 A30,30 0 0 0 170,30 L170,90 L-170,90 L-170,30 A30,30 0 0 0 -170,-30 Z" fill="#ff8fb1" stroke-width="10"/><path d="M-90,-40 L90,-40 M-90,0 L90,0 M-90,40 L30,40" stroke="#0d0f22" stroke-width="8" opacity=".5" stroke-linecap="round"/>'
    cert = '<rect class="rk" x="-150" y="-110" width="300" height="220" rx="10" fill="#f7f3ea" stroke-width="10"/><rect x="-126" y="-86" width="252" height="172" fill="none" stroke="#c98b2c" stroke-width="6"/><path d="M-80,-40 L80,-40 M-60,-6 L60,-6" stroke="#7a809c" stroke-width="9" stroke-linecap="round"/><circle class="rk" cx="0" cy="48" r="24" fill="#ff8a2a" stroke-width="7"/>'
    a += box('fk-show', g(960, 300, '<rect class="rk" x="-430" y="-80" width="860" height="150" rx="18" fill="#c2477a" stroke-width="12"/><text y="26" text-anchor="middle" style="' + F + ';font-size:96px;fill:#fff">sports card show</text>', 1, 0, 'id="fk-sign"') + '<path class="rk" d="M300,820 L1620,820 L1620,870 L300,870 Z" fill="#a0714f" stroke-width="10"/>' +
        g(560, 690, tick, 1.1, 0, 'id="fk-tk" data-in="36,0.4,pop"') + g(1360, 680, cert, 1.1, 0, 'id="fk-ct" data-in="36,0.8,pop"') + g(960, 640, arrow(200, '#ffb35c', 18), 1, 0, 'data-in="36,0.84,fade"') + g(960, 730, arrow(200, '#ffb35c', 18), 1, 180, 'data-in="36,0.84,fade"') + lab(960, 980, 'List (2003)', '36,0.1,fade', 50, '#c9d3ef'), '36,0.0,fade', '37,0.0')
    def crowd(x0, n, k, c, cl):
        return ''.join(head(x0 + (i % 11) * 72, 420 + (i // 11) * 120, '#ff8a2a' if i < k else '#54639f', cl if i < k else '').replace('translate(', 'translate(') for i in range(n))
    a += box('fk-cr', '<g>' + crowd(110, 44, 3, '', 'fk-a') + '</g><g>' + crowd(1050, 30, 14, '', 'fk-b') + '</g>' + lab(470, 320, 'rarely trade', '37,0.0,fade', 66) + lab(1410, 320, 'trade 6+ times a month', '37,0.5,fade', 66) + pop(470, 1010, '3 of 44', '37,0.25,pop', 130) + pop(1410, 1010, '14 of 30', '37,0.78,pop', 130) +
        lab(960, 160, 'who swapped? (no pull = about half)', '37,0.05,fade', 60, '#ffd27a'), '37,0.0,fade', '38,0.0')
    a += box('fk-nd', rig('kid', 'f3', 520, 720, .6, dict(mouth='smile', brows='up', look=[70, 10], shirt='#c2477a')) + g(980, 640, tick, .9, 0, 'id="fk-h1"') + g(1400, 640, cert, .9, 0, 'id="fk-h2"') + g(1190, 330, stamp('not detected', 600), 1, -6, 'data-in="38,0.55,pop"') + lab(1190, 880, 'experienced traders', '38,0.05,fade', 66), '38,0.0,fade', '39,0.0')
    a += box('fk-why', rig('kid', 'f4', 480, 780, .52, dict(mouth='o', brows='mad', look=[70, 0], shirt='#4fb3a9')) + rig('kid', 'f5', 1440, 780, .52, dict(mouth='flat', brows='mad', look=[-70, 0], shirt='#8f7dff')) + g(620, 340, bubble('loss aversion!', 520, fs=74), 1, 0, 'data-in="39,0.2,pop"') + g(1290, 340, bubble('or the setup?', 500, side=1, fs=74), 1, 0, 'data-in="39,0.5,pop"'), '39,0.0,fade', '40,0.0')
    a += box('fk-pull', g(1440, 700, mug(), 1.6, 0, 'id="fk-pm"') + '<path d="M700,760 C900,800 1100,790 1300,730" fill="none" stroke="#0d0f22" stroke-width="26" stroke-linecap="round"/><path d="M700,760 C900,800 1100,790 1300,730" fill="none" stroke="#e3c79a" stroke-width="12" stroke-linecap="round"/>' + rig('kid', 'f6', 560, 740, .58, dict(mouth='worry', brows='worry', look=[80, 0])) + pop(1240, 330, 'a pull', '40,0.2,pop', 150) + lab(1240, 440, 'not a life sentence', '40,0.6,fade', 68), '40,0.0,fade')
    scene('fair', 'fk', a, '''
    Rig.blinks(tl, "f1", 0, A("35,0")); tl.fromTo("#f1b", { y: 200 }, { y: 0, duration: 0.5, ease: "back.out(1.6)" }, 0);
    tl.fromTo("#fk-card", { y: -300 }, { y: 0, duration: 0.6, ease: "back.out(1.4)" }, A("35,0")); Rig.blinks(tl, "f2", A("35,0"), A("36,0")); Rig.brows(tl, "f2", "flat", A("35,0.4")); Rig.brows(tl, "f2", "up", A("35,0.72")); bob("#f2b", A("35,0.72"), 3, 0.2, 30);
    tl.to("#fk-sign", { rotation: 1.6, svgOrigin: "0 -80", duration: 0.6, yoyo: true, repeat: 9, ease: "sine.inOut" }, A("36,0"));
    bob("#fk-tk", A("36,0.5"), 9, 0.3); bob("#fk-ct", A("36,0.88"), 3, 0.3);
    tl.to(".fk-a", { y: -26, duration: 0.25, yoyo: true, repeat: 7, stagger: 0.08, ease: "sine.inOut" }, A("37,0.22"));
    tl.to(".fk-b", { y: -26, duration: 0.25, yoyo: true, repeat: 5, stagger: 0.04, ease: "sine.inOut" }, A("37,0.72"));
    Rig.blinks(tl, "f3", A("38,0"), A("39,0")); Rig.mouth(tl, "f3", "smile", "grin", A("38,0.4"));
    tl.to("#fk-h1", { x: 466, duration: 0.7, ease: "power2.inOut" }, A("38,0.2")); tl.to("#fk-h2", { x: -466, duration: 0.7, ease: "power2.inOut" }, A("38,0.2"));
    Rig.blinks(tl, "f4", A("39,0"), A("40,0")); Rig.blinks(tl, "f5", A("39,0"), A("40,0"), 0.4); bob("#f4b", A("39,0.2"), 3, 0.16); bob("#f5b", A("39,0.5"), 3, 0.16); Rig.mouth(tl, "f5", "flat", "o", A("39,0.5"));
    Rig.blinks(tl, "f6", A("40,0"), A("40,1") + 1); tl.to("#f6b", { x: 40, duration: 0.35, yoyo: true, repeat: 3, ease: "sine.inOut" }, A("40,0.05")); tl.to("#fk-pm", { x: 20, duration: 0.35, yoyo: true, repeat: 5, ease: "sine.inOut" }, A("40,0.05"));
    Rig.mouth(tl, "f6", "worry", "smile", A("40,0.62")); Rig.brows(tl, "f6", "up", A("40,0.62"));''')

    # ================= three moves: lines 42-44
    badge = lambda n, l: g(200, 190, f'<circle class="rk" r="90" fill="#ff8a2a" stroke-width="10"/><text y="42" text-anchor="middle" style="{F};font-size:120px;fill:#fff">{n}</text>', 1, 0, f'data-in="{l},0.01,pop"')
    card = lambda t1, t2, c: f'<rect class="rk" x="-270" y="-190" width="540" height="380" rx="24" fill="{c}" stroke-width="12"/><text y="-30" text-anchor="middle" style="{F};font-size:74px;fill:#0d0f22">{t1}</text><text y="70" text-anchor="middle" style="{F};font-size:74px;fill:#0d0f22">{t2}</text>'
    a = rig('kid', 'v1', 1610, 780, .5, dict(mouth='smile', brows='up', look=[-60, -10]))
    a += box('mv-1', badge(1, 42) + g(560, 540, card('what would I', 'sell it for?', '#c9d3ef'), 1, -3, 'id="mv-c1"') + g(560, 540, cross(150), 1, 0, 'data-in="42,0.42,pop"') + g(1130, 540, card('what would I', 'pay for it today?', '#ffd27a'), 1, 3, 'id="mv-c2" data-in="42,0.6,pop"') + pop(780, 960, 'flip it', '42,0.12,pop', 120), '42,0.0,fade', '43,0.0')
    ph = '<rect class="rk" x="-220" y="-330" width="440" height="660" rx="44" fill="#2b2f4a" stroke-width="12"/><rect x="-190" y="-290" width="380" height="580" rx="14" fill="#f7f3ea"/>'
    def rowx(yy, t, c, x=''): return f'<rect x="-170" y="{yy}" width="340" height="120" rx="12" fill="#fff" stroke="#c9d3ef" stroke-width="5"/>' + g(-110, yy + 62, bike(), .26) + f'<text x="60" y="{yy+82}" text-anchor="middle" style="{F};font-size:66px;fill:{c}">{t}</text>'
    a += box('mv-2', badge(2, 43) + g(560, 560, ph + rowx(-260, 'asking', '#7a809c') + rowx(-120, 'asking', '#7a809c') + rowx(20, 'asking', '#7a809c'), 1, -3, 'data-in="43,0.72,left"') + g(560, 560, cross(170), 1, 0, 'data-in="43,0.86,pop"') + g(1110, 560, ph + rowx(-260, 'SOLD', '#2e8a45') + rowx(-120, 'SOLD', '#2e8a45') + rowx(20, 'SOLD', '#2e8a45'), 1, 3, 'data-in="43,0.36,up"') + pop(830, 170, 'ask strangers', '43,0.1,pop', 110), '43,0.0,fade', '44,0.0')
    cal = '<rect class="rk" x="-250" y="-220" width="500" height="460" rx="24" fill="#f7f3ea" stroke-width="12"/><rect class="rk" x="-250" y="-220" width="500" height="120" rx="24" fill="#7cf0a8" stroke-width="12"/><text y="-136" text-anchor="middle" style="' + F + ';font-size:78px;fill:#0d0f22">free trial</text>' + ''.join(f'<rect class="mv-d" x="{-206+(i%7)*60}" y="{-70+(i//7)*68}" width="48" height="52" rx="8" fill="#c9d3ef"/>' for i in range(28))
    a += box('mv-3', badge(3, 44) + g(540, 560, cal, 1, -3) + g(540, 610, heart(), 1.7, 0, 'id="mv-ht" data-in="44,0.38,pop"') + g(1120, 560, '<rect class="rk" x="-250" y="-190" width="500" height="380" rx="20" fill="#ffe36e" stroke-width="12"/><text y="-90" text-anchor="middle" style="' + F + ';font-size:72px;fill:#0d0f22">keep it if…</text><path d="M-190,-10 L190,-10 M-190,60 L190,60 M-190,130 L60,130" stroke="#0d0f22" stroke-width="7" opacity=".45" stroke-linecap="round"/>', 1, 4, 'data-in="44,0.78,pop"') + pop(830, 960, 'decide first', '44,0.84,pop', 120), '44,0.0,fade')
    scene('moves', 'mv', a, '''
    tl.fromTo("#v1b", { x: 120 }, { x: 0, duration: 0.45, ease: "expo.out" }, 0); Rig.blinks(tl, "v1", 0, 24);
    tl.fromTo("#mv-c1", { x: -200, opacity: 0 }, { x: 0, opacity: 1, duration: 0.45, ease: "expo.out" }, A("42,0.18"));
    tl.to("#mv-c1", { opacity: 0.5, duration: 0.3 }, A("42,0.5")); bob("#mv-c2", A("42,0.75"), 5, 0.3, 12);
    Rig.mouth(tl, "v1", "smile", "o", A("42,0.45")); Rig.mouth(tl, "v1", "o", "grin", A("42,0.8"));
    Rig.look(tl, "v1", -90, -10, A("43,0.4")); bob("#v1b", A("43,0.4"), 3, 0.2); Rig.mouth(tl, "v1", "grin", "smile", A("43,0.7"));
    tl.to(".mv-d", { attr: { fill: "#ffb35c" }, duration: 0.05, stagger: 0.07 }, A("44,0.08"));
    tl.to("#mv-ht", { scale: 1.15, transformOrigin: "50% 50%", duration: 0.35, yoyo: true, repeat: 7, ease: "sine.inOut" }, A("44,0.46"));
    Rig.brows(tl, "v1", "worry", A("44,0.45")); Rig.mouth(tl, "v1", "smile", "sad", A("44,0.5")); Rig.brows(tl, "v1", "up", A("44,0.8")); Rig.mouth(tl, "v1", "sad", "grin", A("44,0.84")); bob("#v1b", A("44,0.84"), 3, 0.2);''')

    # ================= close: lines 45-47
    a = '<g id="cl-day">' + g(1010, 640, bike(), 1.2, 0, 'id="cl-bk"') + g(1010, 320, tag('$200'), 1.25, -4, 'id="cl-tg"') + '</g>' + rig('kid', 'c1', 400, 760, .58, dict(mouth='smile', brows='up', look=[70, -10]))
    a += pop(1500, 330, 'would you?', '46,0.1,pop', 130, '47,0.0,pop')
    a += '<g data-in="47,0.15,right">' + g(1650, 600, ph + f'<circle class="rk" cx="0" cy="-120" r="92" fill="#3fae5a" stroke-width="8"/>' + g(0, -112, '<g data-rig="nb" data-p="c2" data-o=\'{"mouth":"grin","brows":"up"}\'></g>', .24) + f'<text y="60" text-anchor="middle" style="{F};font-size:64px;fill:#0d0f22">neighbor</text><text y="120" text-anchor="middle" style="{F};font-size:46px;fill:#7a809c">calling…</text><circle class="rk" cx="0" cy="210" r="48" fill="#7cf0a8" stroke-width="8"/>', 1, 0, 'id="cl-ph"') + '</g>'
    scene('close', 'cl', a, '''
    tl.fromTo("#cl-bk", { x: -60 }, { x: 0, duration: 0.6, ease: "expo.out" }, 0); tl.to("#cl-tg", { rotation: 5, svgOrigin: "-160 0", duration: 0.45, yoyo: true, repeat: 11, ease: "sine.inOut" }, 0.2);
    Rig.blinks(tl, "c1", 0, 12);
    Rig.mouth(tl, "c1", "smile", "flat", A("46,0.1")); Rig.brows(tl, "c1", "flat", A("46,0.1")); Rig.look(tl, "c1", 60, -60, A("46,0.35")); Rig.look(tl, "c1", 80, 20, A("46,0.65"));
    Rig.brows(tl, "c1", "worry", A("46,0.75")); Rig.mouth(tl, "c1", "flat", "worry", A("46,0.8"));
    tl.to("#cl-tg", { y: 620, rotation: 40, opacity: 0, duration: 0.7, ease: "power2.in" }, A("47,0.0"));
    tl.to("#cl-ph", { rotation: 3, svgOrigin: "0 0", duration: 0.08, yoyo: true, repeat: 17 }, A("47,0.45"));
    Rig.mouth(tl, "c1", "worry", "smile", A("47,0.5")); Rig.look(tl, "c1", 100, 0, A("47,0.3")); bob("#c1b", A("47,0.6"), 3, 0.2);''')

SH = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'shorts', 'compositions')
def vscene(name, file, p, art, js):
    scene(name, p, art, js, 1080, 1920, SH)
    os.replace(os.path.join(SH, name), os.path.join(SH, file + '.html'))
def ab(l, a, b, y=850, ca='#7cf0a8', cb='#ffb35c'):
    bx = lambda t, c: f'<rect class="rk" x="-230" y="-80" width="460" height="160" rx="30" fill="{c}" stroke-width="10"/><text y="24" text-anchor="middle" style="{F};font-size:68px;fill:#0d0f22">{t}</text>'
    return g(290, y, bx(a, ca), 1, 0, f'data-in="{l},0.35,pop"') + g(790, y, bx(b, cb), 1, 0, f'data-in="{l},0.6,pop"') + lab(540, y + 170, 'answer in the comments', f'{l},0.9,fade', 56)
def shorts():
    # v7a: mug or chocolate (Knetsch 1989, as reported in Kahneman, Knetsch & Thaler 1990, p. 1341-1342)
    kid = rig('kid', 'xk', 540, 1230, .45, dict(mouth='grin', brows='up', look=[-50, -60], shirt='#4fb3a9'))
    a = kid + box('xa-0', g(240, 720, mug(), 1.4, 0, 'id="xa-m"') + g(810, 720, choc(), 1.5, 0, 'id="xa-c"') + '<text class="pop" x="545" y="760" text-anchor="middle" style="font-size:110px">or</text>', out='1,0.0')
    a += box('xa-1', g(220, 640, mug(), 1.3, 0, 'id="xa-m1"') + g(810, 640, choc(), 1.4, 0, 'data-in="1,0.65,right"') + g(545, 610, arrow(170, '#ffb35c', 18), 1, 0, 'data-in="1,0.6,fade"') + g(545, 690, arrow(170, '#ffb35c', 18), 1, 180, 'data-in="1,0.6,fade"') + lab(540, 900, 'swap it?', '1,0.62,fade', 80), '1,0.0,fade', '2,0.0')
    def bar(l, v, t, ic, yy, t2): return f'<g data-in="{l},{t},left">' + g(140, yy, ic, .85) + f'<rect class="rk" x="260" y="{yy-70}" width="500" height="140" rx="16" fill="#6b3d22" stroke-width="10"/></g><rect class="rk" x="260" y="{yy-70}" width="{v*5}" height="140" rx="16" fill="#ff8a2a" stroke-width="10" data-in="{l},{t2},growx"/>' + pop(910, yy + 44, f'{v}%', f'{l},{t2+.06:.2f},pop', 120)
    a += box('xa-2', lab(540, 480, 'took the mug home', '2,0.0,fade', 68) + bar(2, 89, 0.0, mug(), 630, .15) + bar(4, 10, .1, choc(), 860, .62) + lab(140, 760, 'mug first', '2,0.1,fade', 44) + lab(140, 985, 'choc first', '4,0.15,fade', 44), '2,0.0,fade', '5,0.0')
    a += box('xa-3', g(540, 640, mug(), 1.8, 0, 'id="xa-m3"') + g(540, 650, heart(), 1.1, 0, 'data-in="5,0.4,pop"') + pop(540, 920, 'mine.', '5,0.45,pop', 140), '5,0.0,fade', '6,0.0')
    a += box('xa-4', g(290, 600, mug(), 1.2, 0, 'data-in="6,0.2,pop"') + g(790, 600, choc(), 1.2, 0, 'data-in="6,0.4,pop"') + ab(6, 'A: mug', 'B: chocolate', 840), '6,0.0,fade')
    vscene('v7aswap', 'v7a-swap', 'xa', a, """
    Rig.blinks(tl, "xk", 0, 32);
    tl.fromTo("#xa-m", { y: 0 }, { y: -40, duration: 0.3, yoyo: true, repeat: 7, ease: "sine.inOut" }, 0); tl.fromTo("#xa-c", { y: -40 }, { y: 0, duration: 0.3, yoyo: true, repeat: 7, ease: "sine.inOut" }, 0);
    Rig.look(tl, "xk", 60, -60, A("0,0.3")); Rig.look(tl, "xk", -60, -60, A("0,0.6")); bob("#xkb", 0, 5, 0.25);
    Rig.mouth(tl, "xk", "grin", "smile", A("1,0.1")); bob("#xa-m1", A("1,0.1"), 5, 0.3); Rig.look(tl, "xk", 60, -60, A("1,0.65"));
    Rig.look(tl, "xk", -10, -80, A("2,0")); bob("#xkb", A("2,0.3"), 3, 0.2); Rig.brows(tl, "xk", "flat", A("3,0.2")); Rig.look(tl, "xk", 60, -70, A("3,0.4"));
    Rig.brows(tl, "xk", "up", A("4,0.6")); Rig.mouth(tl, "xk", "smile", "o", A("4,0.62")); Rig.widen(tl, "xk", A("4,0.62")); bob("#xkb", A("4,0.62"), 3, 0.16, 40);
    tl.to("#xa-m3", { rotation: 6, svgOrigin: "0 100", duration: 0.45, yoyo: true, repeat: 9, ease: "sine.inOut" }, A("5,0")); Rig.mouth(tl, "xk", "o", "flat", A("5,0.1")); Rig.brows(tl, "xk", "mad", A("5,0.45"));
    Rig.brows(tl, "xk", "up", A("6,0.1")); Rig.mouth(tl, "xk", "flat", "smile", A("6,0.1")); Rig.look(tl, "xk", 0, -70, A("6,0.3")); bob("#xkb", A("6,0.9"), 5, 0.3);""")
    # v7b: swap your free gift (List 2003, Table III)
    tick = '<path class="rk" d="M-170,-90 L170,-90 L170,-30 A30,30 0 0 0 170,30 L170,90 L-170,90 L-170,30 A30,30 0 0 0 -170,-30 Z" fill="#ff8fb1" stroke-width="10"/><path d="M-90,-40 L90,-40 M-90,0 L90,0 M-90,40 L30,40" stroke="#0d0f22" stroke-width="8" opacity=".5" stroke-linecap="round"/>'
    cert = '<rect class="rk" x="-150" y="-110" width="300" height="220" rx="10" fill="#f7f3ea" stroke-width="10"/><rect x="-126" y="-86" width="252" height="172" fill="none" stroke="#c98b2c" stroke-width="6"/><path d="M-80,-40 L80,-40 M-60,-6 L60,-6" stroke="#7a809c" stroke-width="9" stroke-linecap="round"/><circle class="rk" cx="0" cy="48" r="24" fill="#ff8a2a" stroke-width="7"/>'
    gift = '<rect class="rk" x="-120" y="-60" width="240" height="170" rx="10" fill="#8f7dff" stroke-width="12"/><rect class="rk" x="-140" y="-100" width="280" height="60" rx="10" fill="#a99aff" stroke-width="12"/><path d="M0,-100 L0,110" stroke="#ffb35c" stroke-width="30"/><path class="rk" d="M0,-104 C-90,-190 -120,-90 0,-104 C90,-190 120,-90 0,-104" fill="#ffb35c" stroke-width="10"/>'
    def crowd(n, k, cl): return ''.join(head(145 + (i % 11) * 79, 600 + (i // 11) * 96, '#ff8a2a' if i < k else '#54639f', cl if i < k else '') for i in range(n))
    kid = rig('kid', 'yk', 540, 1240, .43, dict(mouth='smile', brows='up', look=[0, -70]))
    a = kid + box('xb-0', g(540, 720, gift, 1.7, 0, 'id="xb-g"'), out='1,0.0')
    a += box('xb-1', g(540, 520, '<rect class="rk" x="-400" y="-66" width="800" height="130" rx="18" fill="#c2477a" stroke-width="12"/><text y="26" text-anchor="middle" style="' + F + ';font-size:88px;fill:#fff">sports card show</text>', 1, 0, 'id="xb-s"') + g(260, 790, tick, 1.05, 0, 'id="xb-t" data-in="1,0.35,pop"') + g(830, 790, cert, 1.05, 0, 'data-in="1,0.7,pop"') + g(545, 760, arrow(120, '#ffb35c', 16), 1, 0, 'data-in="1,0.72,fade"') + g(545, 830, arrow(120, '#ffb35c', 16), 1, 180, 'data-in="1,0.72,fade"'), '1,0.0,fade', '2,0.0')
    a += box('xb-2', '<circle class="rk" cx="540" cy="700" r="170" fill="#54639f" stroke-width="12"/><path class="rk" d="M540,530 A170,170 0 0 1 540,870 Z" fill="#ff8a2a" stroke-width="12"/>' + pop(540, 980, 'about half?', '2,0.6,pop', 120), '2,0.0,fade', '3,0.0')
    a += box('xb-3', crowd(44, 3, 'xb-a') + lab(540, 500, 'people who rarely trade', '3,0.0,fade', 68) + pop(540, 1055, '3 of 44', '3,0.55,pop', 100), '3,0.0,fade', '4,0.0')
    a += box('xb-4', crowd(30, 14, 'xb-b') + lab(540, 500, 'trade 6+ times a month', '4,0.1,fade', 68) + pop(540, 1030, '14 of 30', '4,0.75,pop', 140), '4,0.0,fade', '5,0.0')
    a += box('xb-5', g(300, 700, tick, 1.1, 0, 'id="xb-l"') + g(780, 700, cert, 1.1, 0, 'id="xb-r"') + pop(540, 960, 'less grip', '5,0.6,pop', 130), '5,0.0,fade', '6,0.0')
    a += box('xb-6', g(540, 580, '<path class="rk" d="M-180,-90 L180,-90 L160,120 L-160,120 Z" fill="#c9a27a" stroke-width="12"/><text y="50" text-anchor="middle" style="' + F + ';font-size:84px;fill:#0d0f22">old stuff</text>', 1, 0, 'id="xb-bx"') + ab(6, 'A: sell it', 'B: keep it', 850), '6,0.0,fade')
    vscene('v7btrade', 'v7b-trade', 'xb', a, """
    Rig.blinks(tl, "yk", 0, 36);
    tl.fromTo("#xb-g", { rotation: -5 , svgOrigin: "0 110" }, { rotation: 5, svgOrigin: "0 110", duration: 0.3, yoyo: true, repeat: 9, ease: "sine.inOut" }, 0); bob("#ykb", 0, 5, 0.25);
    Rig.mouth(tl, "yk", "smile", "o", A("0,0.55")); Rig.mouth(tl, "yk", "o", "smile", A("1,0.1"));
    tl.to("#xb-s", { rotation: 2, svgOrigin: "0 -66", duration: 0.6, yoyo: true, repeat: 11, ease: "sine.inOut" }, A("1,0")); bob("#xb-t", A("1,0.45"), 9, 0.3); Rig.look(tl, "yk", -60, -60, A("1,0.35")); Rig.look(tl, "yk", 60, -60, A("1,0.7"));
    Rig.look(tl, "yk", 0, -80, A("2,0")); Rig.brows(tl, "yk", "flat", A("2,0.2")); bob("#ykb", A("2,0.6"), 3, 0.2);
    tl.to(".xb-a", { y: -28, duration: 0.25, yoyo: true, repeat: 7, stagger: 0.1, ease: "sine.inOut" }, A("3,0.5")); Rig.brows(tl, "yk", "up", A("3,0.55"));
    tl.to(".xb-b", { y: -28, duration: 0.25, yoyo: true, repeat: 5, stagger: 0.05, ease: "sine.inOut" }, A("4,0.65")); Rig.mouth(tl, "yk", "smile", "o", A("4,0.75")); Rig.widen(tl, "yk", A("4,0.75")); bob("#ykb", A("4,0.75"), 3, 0.16, 40);
    tl.to("#xb-l", { x: 480, duration: 0.8, ease: "power2.inOut" }, A("5,0.25")); tl.to("#xb-r", { x: -480, duration: 0.8, ease: "power2.inOut" }, A("5,0.25")); Rig.mouth(tl, "yk", "o", "grin", A("5,0.5"));
    bob("#xb-bx", A("6,0.1"), 7, 0.3); Rig.mouth(tl, "yk", "grin", "smile", A("6,0.2")); bob("#ykb", A("6,0.8"), 5, 0.3);""")
if __name__ == '__main__':
    film(); shorts(); print('scenes ok')
