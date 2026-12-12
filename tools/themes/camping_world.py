"""Camping miniature (assets/themes/camping/world.svg): pine forest at dusk,
canvas A-frame tent lit from inside, crackling campfire with log seats,
lantern post, trail sign, a little lake with a canoe, string lights between
the trees, moon, stars and fireflies.
Run: python3 tools/themes/camping_world.py"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from scene import Scene, RED, RED_D, CREAM, GOLD, GOLD_L, TEAL, NAVY

s = Scene('cp', 'A miniature campsite: pine trees, lit tent, campfire with log seats, lantern, lake and canoe', seed=33)
A, u = s.A, s.u
s.defs('''<linearGradient id="cp-pineD" x1="0" x2="1"><stop offset="0" stop-color="#123a24"/><stop offset=".5" stop-color="#1e5a36"/><stop offset="1" stop-color="#0e2e1c"/></linearGradient>
<linearGradient id="cp-pine" x1="0" x2="1"><stop offset="0" stop-color="#1d5a34"/><stop offset=".5" stop-color="#2f8048"/><stop offset="1" stop-color="#174a2a"/></linearGradient>
<linearGradient id="cp-canvas" x1="0" x2="1"><stop offset="0" stop-color="#b8571a"/><stop offset=".5" stop-color="#f08a2a"/><stop offset="1" stop-color="#9a4012"/></linearGradient>
<linearGradient id="cp-lake" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#4a8aa0"/><stop offset="1" stop-color="#1d4a5e"/></linearGradient>
<radialGradient id="cp-moon" cx="40%" cy="40%" r="60%"><stop offset="0" stop-color="#fffbe6"/><stop offset="1" stop-color="#f2d98a"/></radialGradient>''')

s.floor('#6e9a4a', '#4a7a32', '#2a4a1a', rim='#1e2e10')
A('<path d="M250 300 Q330 252 460 246" fill="none" stroke="#c9a76a" stroke-width="14" opacity=".55" stroke-linecap="round"/>')  # trail

# moon and stars
A('<circle cx="560" cy="40" r="20" fill="url(#cp-moon)"/><circle cx="560" cy="40" r="34" fill="#fff6c8" opacity=".18"/>')
for (x, y) in ((420, 30), (470, 56), (620, 70), (380, 60), (650, 30), (300, 34), (500, 20)):
    s.bulb(x, y, 1.6, '#fffbe6')

def pine(x, base, h, w, grad):
    A(f'<rect x="{x-4}" y="{base-14}" width="8" height="16" fill="#5a3510"/>')
    tiers = 4
    for t in range(tiers):
        tw = w * (1 - t * 0.2)
        ty = base - 10 - t * h / tiers * 0.9
        A(f'<path d="M{x-tw/2:.1f} {ty:.1f} L{x} {ty - h/tiers*1.5:.1f} L{x+tw/2:.1f} {ty:.1f} Q{x} {ty+6:.1f} {x-tw/2:.1f} {ty:.1f} Z" fill="url(#{grad})" stroke="#0b2414" stroke-width=".8"/>')

# back row of dark pines
for (x, b, h, w) in ((40, 250, 150, 70), (96, 246, 120, 56), (150, 248, 160, 74), (606, 248, 150, 70), (656, 252, 120, 58), (520, 242, 110, 52)):
    pine(x, b, h, w, 'cp-pineD')

# lake with canoe (left front)
A('<ellipse cx="110" cy="262" rx="88" ry="16" fill="url(#cp-lake)"/>')
A('<path class="ws-slide" style="--slide:-24px;animation-duration:3s" d="M40 260 h24 m12 0 h24 m12 0 h24 m12 0 h24 m12 0 h24" stroke="#bfe6f0" stroke-width="1.4" opacity=".6"/>')
A('<g class="ws-rock" style="transform-origin:100px 258px;animation-duration:3.4s"><path d="M70 254 Q100 266 132 254 Q128 262 100 264 Q74 262 70 254 Z" fill="#b8481a" stroke="#5a1e08" stroke-width="1.2"/>'
  '<line x1="92" y1="246" x2="112" y2="266" stroke="#8a5a26" stroke-width="2"/></g>')

# string lights between two front pines across the clearing
s.strand(190, 120, 470, 110, 36, n=34)

# tent (A-frame canvas, open door lit from inside)
TX = 270
A(f'<path d="M{TX-86} 252 L{TX} 136 L{TX+86} 252 Z" fill="url(#cp-canvas)" stroke="#5a2408" stroke-width="2"/>')
A(f'<path d="M{TX} 136 L{TX+30} 252 L{TX+86} 252 Z" fill="#000" opacity=".18"/>')
A(f'<path d="M{TX-30} 252 L{TX} 176 L{TX+30} 252 Z" fill="url(#cp-glow)"/>')
A(f'<path d="M{TX} 176 L{TX-30} 252 L{TX-44} 252 Z" fill="#f6a24a" stroke="#5a2408" stroke-width="1"/>')
A(f'<path d="M{TX} 176 L{TX+30} 252 L{TX+42} 248 Z" fill="#d06a22" stroke="#5a2408" stroke-width="1"/>')
A(f'<line x1="{TX}" y1="136" x2="{TX}" y2="126" stroke="#5a3510" stroke-width="3"/>')
A(f'<line x1="{TX-86}" y1="252" x2="{TX-104}" y2="262" stroke="#d9c6a0" stroke-width="1"/><line x1="{TX+86}" y1="252" x2="{TX+104}" y2="262" stroke="#d9c6a0" stroke-width="1"/>')
s.shadow(TX, 96)
s.bulb(TX, 222, 3.4)  # lamp glowing inside

# front pines framing the clearing
pine(190, 258, 150, 74, 'cp-pine')
pine(470, 254, 140, 66, 'cp-pine')

# campfire with stone ring and log seats
FX = 390
s.shadow(FX, 44, 262, .35)
A(f'<ellipse cx="{FX}" cy="256" rx="60" ry="30" fill="#ffb43a" opacity=".22" filter="url(#cp-blur)"/>')
A(f'<rect x="{FX-58}" y="236" width="30" height="12" rx="6" fill="#7a4a1c" stroke="#3b1e08" stroke-width="1"/>'
  f'<rect x="{FX+30}" y="238" width="30" height="12" rx="6" fill="#7a4a1c" stroke="#3b1e08" stroke-width="1"/>')
for k in range(9):
    a = math.pi * (0.05 + 0.9 * k / 8)
    A(f'<ellipse cx="{FX + 26*math.cos(a):.1f}" cy="{254 + 6*math.sin(a):.1f}" rx="7" ry="5" fill="#8a8a8a" stroke="#4a4a4a" stroke-width=".8"/>')
A(f'<path d="M{FX-18} 254 L{FX+16} 244 M{FX-16} 244 L{FX+18} 254" stroke="#5a3510" stroke-width="6" stroke-linecap="round"/>')
s.flame(FX - 6, 250, 1.1)
s.flame(FX + 7, 251, 0.8, .4)
for (x, y) in ((FX - 4, 212), (FX + 10, 200), (FX - 12, 196), (FX + 4, 186)):
    s.bulb(x, y, 1.4, '#ffcf6a')

# lantern on a post and trail sign
A('<rect x="532" y="186" width="5" height="72" fill="#5a3510"/><path d="M534 188 h22 v6" fill="none" stroke="#3b2410" stroke-width="2"/>')
A('<g class="ws-rock" style="transform-origin:556px 194px;animation-duration:2.6s"><rect x="548" y="196" width="16" height="22" rx="3" fill="url(#cp-glow)" stroke="url(#cp-brassH)" stroke-width="2"/>'
  '<path d="M546 196 h20 l-4 -5 h-12 Z" fill="url(#cp-brass)"/></g>')
s.bulb(556, 208, 3.2)
A('<rect x="590" y="214" width="5" height="44" fill="#5a3510"/>')
A('<path d="M572 214 h44 l8 8 l-8 8 h-44 Z" fill="#8a5a26" stroke="#3b2410" stroke-width="1.2"/>')
A('<text x="594" y="226" text-anchor="middle" font-family="Georgia, serif" font-weight="700" font-size="10" fill="#fff4d6">TRAIL</text>')

# fireflies
for (x, y) in ((140, 190), (330, 120), (450, 200), (500, 160), (210, 210), (640, 190), (90, 150)):
    A(f'<g class="ws-bob" style="animation-duration:{2 + random.random()*2:.1f}s">')
    s.bulb(x, y, 1.8, '#e8ff9a')
    A('</g>')
s.footlights()
s.save('assets/themes/camping/world.svg')
