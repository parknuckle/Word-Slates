"""Space miniature (assets/themes/space/world.svg): a starry sky, a ringed
planet with an orbiting moon, a streaking comet, a rocket lifting off its pad
with a flickering flame, and a cratered moon floor with a little flag.
Run: python3 tools/themes/space_world.py"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from scene import Scene, RED, CREAM, GOLD, GOLD_L, TEAL, NAVY

s = Scene('sp', 'A miniature space scene: stars, a ringed planet with a moon, a comet, a rocket lifting off and a cratered moon floor', seed=9)
A, u = s.A, s.u
s.defs('''<radialGradient id="sp-sky" cx="50%" cy="60%" r="60%"><stop offset="0" stop-color="#3a3a8a"/><stop offset=".6" stop-color="#1a1a4a"/><stop offset="1" stop-color="#0a0a22" stop-opacity="0"/></radialGradient>
<radialGradient id="sp-planet" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#ffd9a0"/><stop offset=".5" stop-color="#e08a4a"/><stop offset="1" stop-color="#7a3418"/></radialGradient>
<radialGradient id="sp-moon" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#8a90a8"/></radialGradient>
<linearGradient id="sp-hull" x1="0" x2="1"><stop offset="0" stop-color="#9aa0aa"/><stop offset=".35" stop-color="#ffffff"/><stop offset=".7" stop-color="#d0d4dc"/><stop offset="1" stop-color="#7a808a"/></linearGradient>
<linearGradient id="sp-tail" x1="1" x2="0"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#8ad8ff" stop-opacity="0"/></linearGradient>''')

A('<ellipse cx="340" cy="150" rx="340" ry="160" fill="url(#sp-sky)"/>')
for k in range(34):
    x, y = random.uniform(20, 660), random.uniform(10, 220)
    if 260 < x < 420 and y > 60: continue
    s.bulb(x, y, random.uniform(1, 2.2), '#ffffff')

# ringed planet with an orbiting moon (left)
A('<ellipse cx="130" cy="120" rx="78" ry="18" fill="none" stroke="#f3d39a" stroke-width="7" opacity=".55" transform="rotate(-16 130 120)"/>')
A('<circle cx="130" cy="120" r="44" fill="url(#sp-planet)"/>')
A('<path d="M90 108 q40 10 82 -4 M92 126 q40 10 78 -2" stroke="#a8542a" stroke-width="4" fill="none" opacity=".45"/>')
A('<path d="M56 141 A78 18 -16 0 0 205 98" fill="none" stroke="#f3d39a" stroke-width="7" opacity=".9" transform="rotate(0)"/>')
A('<g class="ws-spin" style="--cx:130px;--cy:120px;animation-duration:14s"><g class="ws-upright" style="transform-origin:130px 52px;animation-duration:14s"><circle cx="130" cy="52" r="10" fill="url(#sp-moon)"/></g></g>')

# comet (top right)
A('<g class="ws-bob" style="animation-duration:2.6s"><path d="M470 66 L612 34 L618 46 Z" fill="url(#sp-tail)"/>'
  '<circle cx="616" cy="40" r="8" fill="#ffffff"/><circle cx="616" cy="40" r="16" fill="#8ad8ff" opacity=".3"/></g>')

# cratered moon floor
s.floor('#d8dce6', '#a8aebe', '#5a6072', rim='#2a2e3a')
for (x, y, r) in ((140, 252, 18), (250, 266, 12), (450, 258, 16), (560, 250, 10), (610, 270, 14)):
    A(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.35:.1f}" fill="#6a7082" opacity=".55"/><ellipse cx="{x}" cy="{y-1}" rx="{r*.8:.1f}" ry="{r*.25:.1f}" fill="#8a90a2" opacity=".6"/>')

# launch pad and rocket (centre), lifting and settling
X = 340
A(f'<rect x="{X-62}" y="244" width="124" height="12" rx="3" fill="#4a4e58"/><path d="M{X-48} 244 L{X-38} 160 M{X+48} 244 L{X+38} 160" stroke="#c8212b" stroke-width="5"/>'
  f'<path d="M{X-44} 220 h88 M{X-41} 196 h82" stroke="#c8212b" stroke-width="3"/>')
A('<g class="ws-bob" style="animation-duration:1.8s">')
A(f'<g transform="translate(0 460) scale(1 -1)">'); s.flame(X, 230, 1.1, 0); A('</g>')
A(f'<path d="M{X-22} 216 L{X-40} 238 L{X-22} 232 Z M{X+22} 216 L{X+40} 238 L{X+22} 232 Z" fill="#c8212b" stroke="#7d0f14"/>')
A(f'<path d="M{X-22} 228 L{X-22} 110 Q{X} 52 {X+22} 110 L{X+22} 228 Z" fill="url(#sp-hull)" stroke="#5a5f68" stroke-width="1.6"/>')
A(f'<path d="M{X-14} 82 Q{X} 58 {X+14} 82 Z" fill="#c8212b"/><circle cx="{X}" cy="134" r="11" fill="#25335e" stroke="url(#sp-hull)" stroke-width="4"/>'
  f'<circle cx="{X-3}" cy="131" r="4" fill="#8ad8ff" opacity=".8"/><path d="M{X-22} 196 h44" stroke="#c8212b" stroke-width="5"/>'
  f'<path d="M{X-6} 228 v12 h12 v-12" fill="#5a5f68"/>')
A('</g>')
s.shadow(X, 70, 262)

# planet-flag and a little satellite
A('<line x1="520" y1="252" x2="520" y2="196" stroke="#d0d4dc" stroke-width="3"/>')
A('<path class="ws-wave" style="transform-origin:520px 200px" d="M520 196 h34 v22 h-34 Z" fill="#1f7f86"/><text x="537" y="212" text-anchor="middle" font-family="Georgia, serif" font-weight="700" font-size="12" fill="#ffe08a">W</text>')
A('<g class="ws-bob" style="animation-duration:3s"><rect x="236" y="56" width="14" height="14" fill="#e7b43c" stroke="#8a5a14"/><rect x="208" y="58" width="24" height="10" fill="#25335e" stroke="#8ad8ff"/><rect x="254" y="58" width="24" height="10" fill="#25335e" stroke="#8ad8ff"/></g>')
s.footlights()
s.save('assets/themes/space/world.svg')
