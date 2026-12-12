"""Compose and synthesize the Wordslates sound effects and music loop.

No sample libraries: every sound is built here from simple instruments
(plucked strings, bells, bowed-string pads, a soft brass voice) through a
small hall reverb, then encoded as small MP3s in assets/audio/.
Replace any file with a recorded version of the same name at any time.

    python3 tools/audio/make_audio.py
"""
import os, subprocess, tempfile
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100
OUT = 'assets/audio'
rng = np.random.default_rng(7)

def t_(d): return np.arange(int(d * SR)) / SR
def hz(note):  # 'A4' -> Hz
    names = {'C': -9, 'C#': -8, 'D': -7, 'D#': -6, 'E': -5, 'F': -4, 'F#': -3, 'G': -2, 'G#': -1, 'A': 0, 'A#': 1, 'B': 2,
             'Db': -8, 'Eb': -6, 'Gb': -3, 'Ab': -1, 'Bb': 1}
    n, o = note[:-1], int(note[-1])
    return 440.0 * 2 ** ((names[n] + 12 * (o - 4)) / 12)

def env(n, a, d, s=0.0, r=0.0, total=None):
    """Linear attack, exponential decay towards sustain s."""
    x = np.zeros(n)
    ai = max(1, int(a * SR)); x[:ai] = np.linspace(0, 1, ai)
    rest = np.arange(n - ai) / SR
    x[ai:] = s + (1 - s) * np.exp(-rest / max(d, 1e-4))
    if r:
        ri = int(r * SR); x[-ri:] *= np.linspace(1, 0, ri)
    return x

def lp(x, f, order=2): return sosfilt(butter(order, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, order=2): return sosfilt(butter(order, f, 'high', fs=SR, output='sos'), x)
def bp(x, lo, hi, order=2): return sosfilt(butter(order, [lo, hi], 'band', fs=SR, output='sos'), x)

def mix(dst, src, at):
    i = int(at * SR); n = min(len(src), len(dst) - i)
    if n > 0: dst[i:i + n] += src[:n]

def reverb(x, seconds=2.2, wet=0.25, bright=5000):
    n = int(seconds * SR)
    ir = rng.standard_normal(n) * np.exp(-np.arange(n) / SR * (6.9 / seconds))
    ir = lp(ir, bright); ir[:int(0.012 * SR)] = 0; ir /= np.sqrt(np.sum(ir ** 2))
    y = fftconvolve(x, ir)
    out = np.zeros(len(y)); out[:len(x)] = x
    return out * (1 - wet) + y * wet

# ---------------- instruments ----------------
def bell(f, d=1.4, amp=1.0):
    """Celesta / glockenspiel: slightly inharmonic partials, fast attack."""
    t = t_(d)
    parts = [(1, 1.0, 1.0), (2.0, .38, .55), (3.01, .16, .35), (4.16, .08, .22), (5.43, .05, .15)]
    y = sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t / (dd * d * .6)) for m, a, dd in parts)
    return amp * y * env(len(t), .002, 10)

def pluck(f, d=1.6, amp=1.0, bright=0.5):
    """Karplus-Strong harp-like string."""
    n = int(d * SR); p = max(2, int(SR / f))
    buf = rng.uniform(-1, 1, p); buf = lp(buf, 2000 + 6000 * bright)
    y = np.zeros(n)
    for i in range(n):
        y[i] = buf[i % p]
        buf[i % p] = 0.5 * (buf[i % p] + buf[(i + 1) % p]) * 0.996
    return amp * y * env(n, .001, 10)

def strings(f, d, amp=1.0, att=0.6, rel=0.8, cutoff=2600):
    """Bowed-string pad: a few detuned sawtooth voices, gentle vibrato, filtered."""
    t = t_(d); y = np.zeros_like(t)
    for det in (-0.12, 0.0, 0.13):
        ff = f * 2 ** (det / 12)
        vib = 1 + 0.003 * np.sin(2 * np.pi * (4.8 + det) * t + rng.uniform(0, 6))
        ph = 2 * np.pi * np.cumsum(ff * vib) / SR
        y += sum(np.sin(k * ph) / k for k in range(1, 9))
    y = lp(y / 3, cutoff)
    e = np.minimum(1, t / att) * np.minimum(1, np.maximum(0, (d - t) / rel))
    return amp * y * e

def brass(f, d, amp=1.0):
    """Soft brass: saw with an opening filter."""
    t = t_(d)
    ph = 2 * np.pi * f * t * (1 + 0.002 * np.sin(2 * np.pi * 5.5 * t))
    y = sum(np.sin(k * ph) / k for k in range(1, 14))
    cut = 900 + 2400 * (1 - np.exp(-t / 0.08))
    # time-varying filter approximated by mixing two filtered copies
    y = lp(y, 1100) * (1 - (cut - 900) / 2400) + lp(y, 3300) * ((cut - 900) / 2400)
    return amp * y * env(len(t), .03, .5, .55, min(.25, d * .4))

def wood(f=900, amp=1.0):
    t = t_(.09)
    body = np.sin(2 * np.pi * f * t) * np.exp(-t / .018) + .5 * np.sin(2 * np.pi * f * 2.3 * t) * np.exp(-t / .010)
    tap = bp(rng.standard_normal(len(t)), 1500, 5000) * np.exp(-t / .004)
    return amp * (0.7 * body + 0.35 * tap)

def finish(y, name, peak, bitrate='96k', channels=1, trim=True):
    y = y / (np.max(np.abs(y)) + 1e-9) * peak
    if trim:  # drop the silent end of the reverb tail (below -54 dB)
        loud = np.nonzero(np.abs(y) > peak * 0.002)[0]
        y = y[:loud[-1] + int(0.05 * SR)] if len(loud) else y
    if trim:  # one-shot sounds end in a short fade; the music loop must not
        fade = int(0.01 * SR); y[-fade:] *= np.linspace(1, 0, fade)
    with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as f:
        wav = f.name
    import wave
    data = (np.clip(y, -1, 1) * 32767).astype('<i2')
    with wave.open(wav, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(data.tobytes())
    out = os.path.join(OUT, name + '.mp3')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav, '-ac', str(channels), '-c:a', 'libmp3lame', '-b:a', bitrate, out], check=True)
    os.unlink(wav)
    print(f'{out}: {len(y)/SR:.2f}s, {os.path.getsize(out)//1024} KB')

# ---------------- sound effects ----------------
def sfx_click():
    y = wood(980, 1.0)
    return finish(np.concatenate([y, np.zeros(int(.02 * SR))]), 'tile-click', .45, '64k')

def sfx_correct():
    y = np.zeros(int(1.6 * SR))
    for i, (n, a) in enumerate((('G5', .8), ('C6', .9), ('E6', 1.0))):
        mix(y, bell(hz(n), 1.3, a), i * .07)
    mix(y, bell(hz('G6'), 1.1, .35), .22)
    return finish(reverb(y, 1.6, .22), 'word-correct', .6)

def sfx_wrong():
    t = t_(.42)
    f = 150 * np.exp(-t / .5) + 90
    ph = 2 * np.pi * np.cumsum(f) / SR
    thud = (np.sin(ph) + .25 * np.sin(2 * ph)) * env(len(t), .004, .09)
    soft = lp(rng.standard_normal(len(t)), 400) * env(len(t), .002, .03) * .4
    y = thud + soft
    y2 = np.zeros(int(.6 * SR)); mix(y2, y, 0); mix(y2, .55 * lp(brass(hz('D3'), .28, 1), 700), .08)
    return finish(reverb(lp(y2, 1800), .8, .12), 'word-wrong', .5)

def sfx_chest():
    d = 3.6
    y = np.zeros(int(d * SR))
    # rising harp glissando through D major, two and a half octaves
    notes = ['D4', 'F#4', 'A4', 'D5', 'F#5', 'A5', 'D6', 'F#6', 'A6', 'D7']
    for i, n in enumerate(notes):
        mix(y, pluck(hz(n), 1.6, .55 + .04 * i, .6), i * .075)
    # sparkle: bells tumbling down while the chord blooms
    for i, n in enumerate(['A6', 'F#6', 'D7', 'A6', 'E7', 'D7']):
        mix(y, bell(hz(n), 1.2, .28), .78 + i * .11 + rng.uniform(0, .02))
    # warm string swell into a final D major chord (the satisfying finish)
    for n in ('D3', 'A3', 'D4', 'F#4', 'A4', 'D5'):
        mix(y, strings(hz(n), 2.6, .22, att=.5, rel=1.2), .72)
    mix(y, bell(hz('D6'), 2.2, .6), 1.55)
    mix(y, bell(hz('A6'), 2.0, .35), 1.58)
    return finish(reverb(y, 2.6, .3), 'chest-reward', .7, '112k')

def sfx_fanfare():
    y = np.zeros(int(2.6 * SR))
    seq = [('G4', 0, .16), ('C5', .18, .16), ('E5', .36, .16), ('G5', .54, 1.3)]
    for n, at, d in seq:
        mix(y, brass(hz(n), d, .7), at)
        mix(y, .45 * brass(hz(n) / 2, d, .7), at)
    for n in ('C4', 'E4', 'G4', 'C5'):
        mix(y, brass(hz(n), 1.3, .32), .54)
    mix(y, bell(hz('C7'), 1.4, .25), .56); mix(y, bell(hz('G6'), 1.4, .2), .62)
    return finish(reverb(y, 1.8, .24), 'level-complete', .65)

# ---------------- music loop ----------------
def music():
    """~32 s loop at 60 bpm in D minor: string pads, a low cello line, a
    music-box / celesta motif and occasional sparkle. No percussion. The
    reverb tail is wrapped back onto the start so the loop is seamless."""
    bar = 4.0
    prog = [('D3', 'F3', 'A3', 'D4'), ('Bb2', 'F3', 'Bb3', 'D4'), ('G2', 'D3', 'G3', 'Bb3'), ('A2', 'E3', 'A3', 'C#4'),
            ('D3', 'F3', 'A3', 'D4'), ('F2', 'C3', 'F3', 'A3'), ('G2', 'D3', 'G3', 'Bb3'), ('A2', 'E3', 'A3', 'C#4')]
    L = bar * len(prog)
    y = np.zeros(int((L + 4) * SR))
    for i, ch in enumerate(prog):
        at = i * bar
        for n in ch:
            mix(y, strings(hz(n), bar + 1.2, .16, att=1.2, rel=1.4, cutoff=2000), at - .3 if i else at)
        mix(y, strings(hz(ch[0]) / 2, bar + 1.0, .12, att=.8, rel=1.2, cutoff=900), at)  # cello
    # celesta motif over the progression (sparse, mysterious)
    motif = {0: ['A5', 'D6', 'F6', 'E6'], 1: ['F5', 'Bb5', 'D6', 'C6'], 2: ['G5', 'Bb5', 'D6', 'A5'], 3: ['E5', 'A5', 'C#6', 'E6'],
             4: ['A5', 'D6', 'F6', 'A6'], 5: ['F5', 'A5', 'C6', 'F6'], 6: ['D6', 'Bb5', 'G5', 'D6'], 7: ['C#6', 'E6', 'A5', None]}
    for i in range(len(prog)):
        for j, n in enumerate(motif[i]):
            if n and not (i % 2 == 1 and j == 3):
                mix(y, bell(hz(n), 1.6, .16 if j else .2), i * bar + j * 1.0 + .5)
    # occasional high sparkle
    for at, n in ((7.25, 'A6'), (15.5, 'F6'), (23.25, 'D7'), (30.6, 'E6')):
        for k in range(3):
            mix(y, bell(hz(n) * (1, 1.5, 2)[k], .9, .06), at + k * .06)
    y = reverb(y, 3.0, .38, bright=4200)
    n = int(L * SR)
    loop = y[:n].copy()
    tail = y[n:]
    loop[:len(tail)] += tail[:n]  # wrap the overhang onto the start
    loop = hp(loop, 45)
    # match the two ends of the loop so the join is click-free
    k = int(0.03 * SR)
    r = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, k))
    head = loop[:k].copy()
    loop[-k:] = loop[-k:] * (1 - r) + (loop[-k:] - loop[-1] + head[0]) * r
    return finish(loop, 'music-theatre', .42, '96k', trim=False)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    sfx_click(); sfx_correct(); sfx_wrong(); sfx_chest(); sfx_fanfare(); music()
