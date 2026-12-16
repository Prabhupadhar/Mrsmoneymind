# Style frames for the minimal money series: one scene ("Buys the hype") in three looks.
def fig(x, y, s, body, head, line, curl=None, coin=None, stop=False, step=0, look=0):
    # simple figure: round head, rounded body, two legs; optional signature curl and a carried coin
    lg = 14 * s
    a = 18 if not stop else 0
    l1 = f'<line x1="{x-10*s}" y1="{y+60*s}" x2="{x-10*s-a*s*(1 if step else -.4)}" y2="{y+110*s}" stroke="{line}" stroke-width="{lg}" stroke-linecap="round"/>'
    l2 = f'<line x1="{x+10*s}" y1="{y+60*s}" x2="{x+10*s+a*s*(.4 if step else 1)}" y2="{y+110*s}" stroke="{line}" stroke-width="{lg}" stroke-linecap="round"/>'
    b = f'<rect x="{x-28*s}" y="{y-10*s}" width="{56*s}" height="{78*s}" rx="{26*s}" fill="{body}"/>'
    h = f'<circle cx="{x+look*4*s}" cy="{y-38*s}" r="{30*s}" fill="{head}"/>'
    c = f'<path d="M{x+look*4*s},{y-66*s} q{8*s},{-22*s} {20*s},{-10*s} q{8*s},{10*s} {-4*s},{14*s}" fill="none" stroke="{curl}" stroke-width="{7*s}" stroke-linecap="round"/>' if curl else ''
    k = f'<circle cx="{x+30*s}" cy="{y+20*s}" r="{16*s}" fill="{coin}"/>' if coin else ''
    return l1 + l2 + b + h + c + k

def gy(x): return 1420 - (x + 60) * (420 / 900)   # the rising price line the crowd walks on
def scene(o):
    W, H = 1080, 1920; px = 840; py = gy(px)
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
    s += f'<rect width="{W}" height="{H}" fill="{o["bg"]}"/>' + o.get('extra', '')
    s += f'<text x="540" y="300" text-anchor="middle" font-family="{o["font"]}" font-size="{o["cap"]}" fill="{o["ink"]}" letter-spacing="{o["ls"]}">{o["t1"]}</text>'
    s += f'<text x="540" y="{300+o["cap"]*1.4}" text-anchor="middle" font-family="{o["font"]}" font-size="{o["cap"]}" fill="{o["acc"]}" letter-spacing="{o["ls"]}">{o["t2"]}</text>'
    # land under the chart line, then the sheer drop
    s += f'<path d="M-60,{gy(-60)} L{px},{py} L{px},{H} L-60,{H}Z" fill="{o["land"]}"/>'
    s += f'<polyline points="-60,{gy(-60)} {px},{py} {px+14},{H}" fill="none" stroke="{o["edge"]}" stroke-width="10" stroke-linejoin="round"/>'
    # labels, small caps, like the reels
    s += f'<text x="170" y="{gy(170)-410}" text-anchor="middle" font-family="{o["font"]}" font-size="30" fill="{o["mute"]}" letter-spacing="3">{o["l1"]}</text>'
    s += f'<text x="520" y="{gy(520)-470}" text-anchor="middle" font-family="{o["font"]}" font-size="30" fill="{o["acc"]}" letter-spacing="3">{o["l2"]}</text>'
    sc = 2.0
    for i, x in enumerate([-40, 130, 300, 750]):
        s += fig(x, gy(x) - 110 * sc, sc, o['crowd'], o['crowd'], o['crowd'], coin=o['acc'], step=i % 2)
    s += f'<g transform="rotate(42 {px+90} {py+380})">' + fig(px + 90, py + 380, sc, o['crowd'], o['crowd'], o['crowd'], coin=o['acc']) + '</g>'
    s += fig(520, gy(520) - 110 * 2.2, 2.2, o['hero'], o['hero'], o['hero'], curl=o['curl'], stop=True, look=1)
    return s + '</svg>'

ORDER = ['A', 'B', 'C']
S = {
 'A': dict(name='A · Ink on paper', bg='#efe9dd', land='#e2dacb', edge='#1b1b1b', ink='#1b1b1b', acc='#d9a400', mute='#8b8475',
           crowd='#9b958a', hero='#1b1b1b', curl='#e0651f', font='Courier New, monospace', cap=48, ls=4, ground=1180, chart_op=1,
           t1='EVERYONE WAS BUYING.', t2='THAT&apos;S WHY IT WAS EXPENSIVE.', l1='BUYS THE HYPE', l2='ASKS WHY'),
 'B': dict(name='B · Night ledger', bg='#0c1411', land='#121c18', edge='#2c3a34', ink='#e9e4d6', acc='#e5b84b', mute='#5f6f66',
           crowd='#3e4a44', hero='#efe8d6', curl='#e0651f', font='Courier New, monospace', cap=48, ls=4, ground=1180, chart_op=1,
           extra=''.join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#16211c" stroke-width="2"/>' for y in range(0, 1920, 64)),
           t1='EVERYONE WAS BUYING.', t2='THAT&apos;S WHY IT WAS EXPENSIVE.', l1='BUYS THE HYPE', l2='ASKS WHY'),
 'C': dict(name='C · Spotlight', bg='#0a0a0a', land='#151515', edge='#333', ink='#f2efe8', acc='#f0b429', mute='#666',
           crowd='#4a4a4a', hero='#f2efe8', curl='#e0651f', font='Helvetica, Arial, sans-serif', cap=46, ls=1, ground=1180, chart_op=1,
           extra='<defs><radialGradient id="sp" cx=".52" cy=".55" r=".35"><stop offset="0" stop-color="#f2efe8" stop-opacity=".16"/><stop offset="1" stop-color="#f2efe8" stop-opacity="0"/></radialGradient></defs><ellipse cx="560" cy="1060" rx="340" ry="420" fill="url(#sp)"/>',
           t1='Everyone was buying.', t2='That&apos;s why it was expensive.', l1='Buys the hype', l2='Asks why'),
}
for k in ORDER:
    open(f'style-{k}.svg', 'w').write(scene(S[k]))
print('ok')
