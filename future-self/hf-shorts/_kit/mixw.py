"""Wordless (music-only) mix: python mixw.py <short dir>. Reads events.json {"dur", "ev": [{"t","type"}]}.
Soft synthesized piano + pad in A minor (Am F C G) at 72 bpm; 'stage' = soft whoosh + low pulse, 'pop' = small tick,
'reveal' = the progression resolves to a held C major bloom. Writes out/mix.wav."""
import json, os, sys
import numpy as np, soundfile as sf
sys.path.insert(0, '/opt/lemo-opuscar')
from core.audio.sfx import SR, lp, hp, add, limit, whoosh, thump, pop

D = os.path.abspath(sys.argv[1]); E = json.load(open(os.path.join(D, 'events.json')))
DUR = float(E['dur']); N = int(DUR * SR); rng = np.random.default_rng(5)
def tt(d): return np.arange(int(d * SR)) / SR
def piano(f, d=2.4, v=.3):
    t = tt(d); x = sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t / (1.4 / k)) for k, a in [(1, 1), (2, .45), (3, .2), (4, .1)])
    return v * x * np.minimum(1, t / .004)
def pad(fs, d, v=.06):
    t = tt(d); x = sum(np.sin(2 * np.pi * f * dt * t) for f in fs for dt in (.997, 1.003))
    return v * lp(x, 1400) * np.minimum(1, t / .8) * np.minimum(1, (d - t) / .8)
A, F, C, G = [110, 220, 261.6, 329.6], [87.3, 174.6, 220, 261.6], [130.8, 196, 261.6, 329.6], [98, 196, 246.9, 293.7]
reveal = next((e['t'] for e in E['ev'] if e['type'] == 'reveal'), DUR)
mu = np.zeros((N, 2)); beat = 60 / 72; bar = beat * 4; prog = [A, F, C, G]
k = 0
while k * bar < reveal - .2:
    ch = prog[k % 4]; t0 = k * bar
    add(mu, pad(ch[1:], min(bar + .6, DUR - t0)), t0, 1, 0)
    add(mu, piano(ch[0] / 2 * 2, 3.0, .32), t0, 1, -.1)
    for i, f in enumerate([ch[1], ch[2], ch[3], ch[2], ch[1] * 2, ch[3], ch[2], ch[3]]):
        tn = t0 + i * beat / 2
        if tn < reveal - .1: add(mu, piano(f * 2, 1.6, .11 + .03 * (i == 0)), tn, 1, .25 if i % 2 else -.25)
    k += 1
end = DUR - reveal  # resolution: C major bloom with a slow arpeggio
add(mu, pad([261.6, 329.6, 392, 523.3], end, .08), reveal, 1, 0)
add(mu, piano(65.4 * 2, end, .36), reveal, 1, 0)
for i, f in enumerate([523.3, 659.3, 784, 1046.5, 784, 659.3]):
    if reveal + i * .45 < DUR: add(mu, piano(f, 2.5, .12), reveal + i * .45, 1, .3 if i % 2 else -.3)
fo = np.zeros((N, 2))
for e in E['ev']:
    t, ty = e['t'], e['type']
    if t >= DUR: continue
    if ty == 'stage': add(fo, whoosh(.45, .22), t, 1, .2); add(fo, thump(.35, 60)[:int(.4 * SR)], t + .05, 1, 0)
    elif ty == 'pop': add(fo, pop(.25), t, 1, e.get('pan', 0))
    elif ty == 'reveal': add(fo, whoosh(.8, .25), t - .3, 1, 0)
# earshot (or any) wav files: 'beds' loop under everything, 'sfx' events play once
def wav(f):
    x, sr = sf.read(os.path.join(D, f), dtype='float32'); x = x.mean(1) if x.ndim > 1 else x
    if sr != SR:
        import soxr; x = soxr.resample(x, sr, SR)
    return x
for b in E.get('beds', []):
    x = wav(b['file']); x = np.tile(x, N // len(x) + 1)[:N] * b.get('gain', .15)
    r = np.minimum(1, np.arange(N) / (.6 * SR)); add(fo, x * r, 0, 1, 0)
for e in E['ev']:
    if e['type'] == 'sfx' and e['t'] < DUR: add(fo, wav(e['file']) * e.get('v', .5), e['t'], 1, e.get('pan', 0))
fade = np.ones(N); n = int(1.5 * SR); fade[-n:] = np.linspace(1, 0, n)
mix = (mu * .8 + fo * .6) * fade[:, None]
mix = limit(mix / (np.abs(mix).max() + 1e-9) * .85, ceil=.89)
os.makedirs(os.path.join(D, 'out'), exist_ok=True)
sf.write(os.path.join(D, 'out', 'mix.wav'), mix.astype(np.float32), SR); print('mixw ok', DUR)
