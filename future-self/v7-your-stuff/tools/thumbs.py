"""Writes thumb-a/index.html and thumb-b/index.html (1280x720)."""
import os, sys, shutil
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import scenes as S
V6 = os.path.join(H, '../../v6-fresh-start/thumb-a')
src = open(V6 + '/index.html').read(); a = src.index('<!-- Thumbnail A'); b = src.index('<div id="root"'); src = src[:a] + src[b:]
i = src.index('<rect width="1280" height="720" fill="url(#bg)"/>'); j = src.index('</svg>', i)
big = lambda x, y, t, sz, f='#fff': f'<text x="{x}" y="{y}" text-anchor="middle" class="big" style="font-size:{sz}px;fill:{f}">{t}</text>'
A = ('<circle cx="650" cy="450" r="330" fill="url(#glow)"/>' + S.g(620, 470, S.mug(), 1.75) + S.rig('kid', 'tk', 220, 560, .62, dict(mouth='grin', brows='up', look=[70, -20])) + S.rig('nb', 'tn', 1075, 570, .58, dict(mouth='o', brows='worry', look=[-80, 0])) +
     big(330, 160, '“$7!”', 170, '#ffb35c') + big(950, 160, '“$3?”', 170, '#9fe3ff'))
B = (S.g(850, 480, S.bike(), 1.5) + S.g(1010, 250, S.tag('$200', w=230), 1.1, -5) + S.rig('kid', 'tk', 240, 540, .66, dict(mouth='flat', brows='mad', look=[60, -10])) +
     big(640, 130, 'WORTH IT… <tspan style="fill:#ff5f6d">TO YOU</tspan>', 125))
for n, body in (('thumb-a', A), ('thumb-b', B)):
    D = os.path.join(H, '..', n); shutil.copytree(V6 + '/assets', D + '/assets', dirs_exist_ok=True)
    open(D + '/index.html', 'w').write(src[:i] + '<rect width="1280" height="720" fill="url(#bg)"/>\n        ' + body + '\n      ' + src[j:])
