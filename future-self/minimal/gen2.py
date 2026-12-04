# Pro minimal style frame: pictogram figures (separate head, rounded limbs), cinematic light, one gold accent.
import math
W, H = 1080, 1920

POSES = {  # joints relative to the hip, figure height = 1 (feet at y=0)
  'walk':  dict(head=(.07, -.885), sh=(.035, -.70), hip=(0, -.40), ea=(.10, -.56), ha=(.15, -.44), eb=(-.05, -.57), hb=(-.11, -.46),
                ka=(.08, -.20), fa=(.14, 0), kb=(-.03, -.20), fb=(-.12, -.005)),
  'phone': dict(head=(.075, -.875), sh=(.035, -.70), hip=(0, -.40), ea=(.09, -.55), ha=(.15, -.66), eb=(.04, -.55), hb=(.13, -.64),
                ka=(.08, -.20), fa=(.14, 0), kb=(-.03, -.20), fb=(-.12, -.005), phone=(.16, -.67)),
  'stand': dict(head=(.03, -.885), sh=(0, -.70), hip=(0, -.40), ea=(.075, -.55), ha=(.095, -.41), eb=(-.07, -.55), hb=(-.09, -.41),
                ka=(.045, -.20), fa=(.065, 0), kb=(-.045, -.20), fb=(-.065, 0)),
  'fall':  dict(head=(.10, -.88), sh=(.05, -.70), hip=(0, -.40), ea=(.16, -.80), ha=(.22, -.93), eb=(-.06, -.82), hb=(-.10, -.96),
                ka=(.12, -.24), fa=(.10, -.04), kb=(-.08, -.22), fb=(-.05, -.02)),
}

def figure(x, y, s, pose, fill, rot=0, flt='', extra=''):
    p = POSES[pose]; P = lambda k: (x + p[k][0] * s, y + p[k][1] * s)
    L = lambda a, b, w: f'<path d="M{P(a)[0]:.1f},{P(a)[1]:.1f} L{P(b)[0]:.1f},{P(b)[1]:.1f}" stroke="{fill}" stroke-width="{w*s:.1f}" stroke-linecap="round"/>'
    LL = lambda a, b, c, w: f'<path d="M{P(a)[0]:.1f},{P(a)[1]:.1f} L{P(b)[0]:.1f},{P(b)[1]:.1f} L{P(c)[0]:.1f},{P(c)[1]:.1f}" fill="none" stroke="{fill}" stroke-width="{w*s:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
    g = LL('hip', 'kb', 'fb', .072) + LL('sh', 'eb', 'hb', .062) + L('sh', 'hip', .135) + LL('hip', 'ka', 'fa', .072) + LL('sh', 'ea', 'ha', .062)
    hx, hy = P('head'); g += f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{.083*s:.1f}" fill="{fill}"/>'
    if 'phone' in p:
        px, py = P('phone'); g += f'<rect x="{px-.022*s:.1f}" y="{py-.035*s:.1f}" width="{.03*s:.1f}" height="{.05*s:.1f}" rx="3" fill="#cfe3ff"/>'
        g += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{.09*s:.1f}" fill="url(#phoneglow)"/>'
    return f'<g transform="rotate({rot} {x} {y})" {flt}>{g}{extra}</g>'

def gy(x): return 1560 - (x + 80) * (420 / 900)   # rising chart edge the crowd walks on
EDGE = 800

def frame(t1, t2, l1, l2):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
    s += '''<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#121212"/><stop offset=".55" stop-color="#0c0c0c"/><stop offset="1" stop-color="#050505"/></linearGradient>
  <linearGradient id="land" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b1b1b"/><stop offset="1" stop-color="#090909"/></linearGradient>
  <radialGradient id="key" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#f6e7c8" stop-opacity=".22"/><stop offset="1" stop-color="#f6e7c8" stop-opacity="0"/></radialGradient>
  <radialGradient id="phoneglow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#9cc4ff" stop-opacity=".45"/><stop offset="1" stop-color="#9cc4ff" stop-opacity="0"/></radialGradient>
  <linearGradient id="hero" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#d9d2c4"/><stop offset=".6" stop-color="#f6f1e6"/><stop offset="1" stop-color="#fff8ea"/></linearGradient>
  <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".9"/></linearGradient>
  <filter id="blur3"><feGaussianBlur stdDeviation="3"/></filter>
  <filter id="blur8"><feGaussianBlur stdDeviation="8"/></filter>
  <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .055 0"/></filter>
</defs>'''
    s += '<rect width="1080" height="1920" fill="url(#bg)"/>'
    # faint candles far behind (finance context), blurred
    c = ''
    for i in range(16):
        x = 60 + i * 64; base = 1040 - i * 22 + (i % 3) * 30; h = 60 + (i * 37) % 70
        c += f'<line x1="{x}" y1="{base-h-25}" x2="{x}" y2="{base+25}" stroke="#2a2a2a" stroke-width="3"/><rect x="{x-12}" y="{base-h}" width="24" height="{h}" fill="#262626"/>'
    s += f'<g filter="url(#blur3)" opacity=".8">{c}</g>'
    # key light on the hero
    s += f'<ellipse cx="520" cy="{gy(520)-170}" rx="330" ry="360" fill="url(#key)"/>'
    # plateau: the price chart
    s += f'<path d="M-80,{gy(-80):.0f} L{EDGE},{gy(EDGE):.0f} L{EDGE},1920 L-80,1920Z" fill="url(#land)"/>'
    s += f'<path d="M-80,{gy(-80):.0f} L{EDGE},{gy(EDGE):.0f}" stroke="#e8b54a" stroke-width="4" filter="url(#glow)"/>'
    s += f'<path d="M{EDGE},{gy(EDGE):.0f} L{EDGE+6},1920" stroke="#2c2c2c" stroke-width="3"/>'
    s += f'<circle cx="{EDGE}" cy="{gy(EDGE):.0f}" r="7" fill="#e8b54a" filter="url(#glow)"/>'
    # crowd: far ones blurred and darker, all on phones
    S = 380
    for x, col, f in [(-60, '#3a3a3a', 'filter="url(#blur3)"'), (120, '#555', ''), (310, '#5e5e5e', ''), (700, '#5a5a5a', '')]:
        s += figure(x, gy(x), S, 'phone', col, flt=f)
    # falling off the edge, fading into the dark
    s += figure(EDGE + 20, gy(EDGE) + 300, S * .95, 'fall', '#4a4a4a', rot=24, flt='opacity=".85"')
    s += figure(EDGE + 40, gy(EDGE) + 620, S * .8, 'fall', '#2e2e2e', rot=70, flt='filter="url(#blur3)" opacity=".55"')
    # hero: stopped, upright, no phone
    s += figure(520, gy(520), S * 1.06, 'stand', '#f3eee4', flt='filter="url(#glow)"')
    # labels
    s += f'<text x="200" y="{gy(200)-S-50:.0f}" text-anchor="middle" font-family="Inter" font-weight="500" font-size="26" fill="#6d6d6d" letter-spacing="6">{l1}</text>'
    s += f'<text x="530" y="{gy(520)-S*1.06-70:.0f}" text-anchor="middle" font-family="Inter" font-weight="600" font-size="26" fill="#e8b54a" letter-spacing="6">{l2}</text>'
    # caption
    s += f'<text x="540" y="330" text-anchor="middle" font-family="Inter Display" font-weight="300" font-size="54" fill="#f1ede4" letter-spacing="1">{t1}</text>'
    s += f'<text x="540" y="404" text-anchor="middle" font-family="Inter Display" font-weight="500" font-size="54" fill="#e8b54a" letter-spacing="1">{t2}</text>'
    s += '<rect width="1080" height="1920" fill="url(#fade)" opacity=".0"/>'
    s += '<rect width="1080" height="1920" filter="url(#grain)"/>'
    return s + '</svg>'

open('pro-1.svg', 'w').write(frame('Everyone was buying.', 'That’s why it was expensive.', 'BUYS THE HYPE', 'ASKS WHY'))
print('ok')

# light variant: same art, ink on warm paper
d = open('pro-1.svg').read()
for a, b in [('#121212', '#f4f0e8'), ('#0c0c0c', '#efe9de'), ('#050505', '#e6dfd1'), ('#1b1b1b', '#e4ddcf'), ('#090909', '#d8cfbe'),
             ('#262626', '#e2dbcd'), ('#2a2a2a', '#ddd5c6'), ('#f6e7c8', '#ffffff'), ('#3a3a3a', '#c9c2b5'), ('#555', '#aaa294'),
             ('#5e5e5e', '#a39b8d'), ('#5a5a5a', '#a69e90'), ('#4a4a4a', '#b5ad9f'), ('#2e2e2e', '#cfc7b9'), ('#f3eee4', '#151515'),
             ('#f1ede4', '#161616'), ('#6d6d6d', '#8d8577'), ('#e8b54a', '#c8901a'), ('#2c2c2c', '#bdb4a4'), ('0 0 0 .055 0', '0 0 0 .035 0')]:
    d = d.replace(a, b)
open('pro-2.svg', 'w').write(d.replace('filter="url(#glow)"><path', '><path'))
