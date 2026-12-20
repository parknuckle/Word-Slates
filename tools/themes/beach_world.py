"""Beach miniature (assets/themes/beach/world.svg): sun over a rolling sea,
a swaying palm, a striped umbrella and towel, a sandcastle with a flag,
a bobbing beach ball, a gliding seagull and shells in the sand.
Run: python3 tools/themes/beach_world.py"""
import math, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from scene import Scene, RED, CREAM, GOLD, GOLD_L, TEAL, TEAL_L, NAVY, PINK

s = Scene('bh', 'A miniature beach: sun, rolling sea, palm tree, striped umbrella, sandcastle, beach ball and a seagull', seed=71)
A, u = s.A, s.u
s.defs('''<radialGradient id="bh-sun" r="50%"><stop offset="0" stop-color="#fffbe0"/><stop offset=".6" stop-color="#ffd25a"/><stop offset="1" stop-color="#f0962a"/></radialGradient>
<linearGradient id="bh-sea" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#5fd0d8"/><stop offset=".6" stop-color="#1f8fa8"/><stop offset="1" stop-color="#16627a"/></linearGradient>
<linearGradient id="bh-trunk" x1="0" x2="1"><stop offset="0" stop-color="#7a4a1e"/><stop offset=".5" stop-color="#b47a3e"/><stop offset="1" stop-color="#6a3c14"/></linearGradient>
<clipPath id="bh-seaclip"><path d="M8 200 Q340 150 672 200 L672 262 L8 262 Z"/></clipPath>''')

# sun with slowly turning rays
A('<g class="ws-spin" style="--cx:520px;--cy:86px;animation-duration:40s">')
for k in range(14):
    a = 2 * math.pi * k / 14
    A(f'<path d="M520 86 L{520+100*math.cos(a-.08):.1f} {86+100*math.sin(a-.08):.1f} L{520+100*math.cos(a+.08):.1f} {86+100*math.sin(a+.08):.1f} Z" fill="#ffe08a" opacity=".3"/>')
A('</g><circle cx="520" cy="86" r="40" fill="url(#bh-sun)"/>')

# the sea, with sliding wave crests
A('<g clip-path="url(#bh-seaclip)"><rect x="0" y="150" width="680" height="120" fill="url(#bh-sea)"/>')
for k, y in enumerate((192, 206, 222)):
    d = ' '.join(f'M{x} {y} q10 -6 20 0 t20 0' for x in range(-40, 720, 64))
    A(f'<path class="ws-slide" style="--slide:{-64 if k % 2 == 0 else 64}px;animation-duration:{3 + k}s" d="{d}" fill="none" stroke="#e8fbff" stroke-width="2" opacity=".75"/>')
A('</g>')

# sandy floor with a foamy shoreline
s.floor('#f8e2aa', '#e4c07a', '#b98a48', rim='#7a5424')
A('<path d="M20 246 Q120 236 220 244 T420 242 T660 246" fill="none" stroke="#fff" stroke-width="4" opacity=".7"/>')

# palm tree (left), fronds sway
A('<path d="M96 258 C88 220 104 180 124 132" fill="none" stroke="url(#bh-trunk)" stroke-width="13" stroke-linecap="round"/>')
for y in range(150, 250, 14):
    A(f'<path d="M{96 + (258 - y) * .2 - 6:.0f} {y} l12 -3" stroke="#5a3010" stroke-width="1.4" opacity=".6"/>')
A('<g class="ws-rock" style="transform-origin:124px 132px">')
for a in (-160, -130, -95, -55, -20, 15):
    r = math.radians(a)
    ex, ey = 124 + 62 * math.cos(r), 132 + 62 * math.sin(r) + 26
    mx, my = 124 + 34 * math.cos(r), 132 + 34 * math.sin(r) - 12
    A(f'<path d="M124 132 Q{mx:.0f} {my:.0f} {ex:.0f} {ey:.0f} Q{mx+6:.0f} {my+12:.0f} 124 136 Z" fill="#3e9a3a" stroke="#1f5a1e" stroke-width="1.2"/>')
A('<circle cx="118" cy="140" r="6" fill="#6a3c14"/><circle cx="130" cy="141" r="6" fill="#7a4a1e"/></g>')

# towel and umbrella (right of centre)
A('<path d="M500 262 L524 238 L614 238 L590 262 Z" fill="#1f7f86" stroke="#0f4a50" stroke-width="1"/>'
  '<path d="M507 255 L597 255 M515 246 L605 246" stroke="#fff6d8" stroke-width="4"/>')
A('<line x1="478" y1="254" x2="486" y2="104" stroke="#e9e2cc" stroke-width="4"/>')
rim = [(400 + i * 172 / 6, 140 - 10 * math.sin(math.pi * i / 6)) for i in range(7)]
for i in range(6):
    (x0, y0), (x1, y1) = rim[i], rim[i + 1]
    A(f'<path d="M486 98 L{x0:.1f} {y0:.1f} Q{(x0+x1)/2:.1f} {(y0+y1)/2+9:.1f} {x1:.1f} {y1:.1f} Z" fill="{RED if i % 2 == 0 else CREAM}" stroke="#7d0f14" stroke-width="1"/>')
A('<circle cx="486" cy="96" r="4" fill="#e9e2cc"/>')
s.shadow(470, 60, 262)

# sandcastle (centre) with waving flag
X = 300
A(f'<path d="M{X-58} 258 L{X-58} 214 L{X+58} 214 L{X+58} 258 Z" fill="#e8c27a" stroke="#a87a3a" stroke-width="1.4"/>')
for dx in (-58, -34, -10, 14, 38):
    A(f'<rect x="{X+dx}" y="206" width="12" height="10" fill="#e8c27a" stroke="#a87a3a" stroke-width="1.2"/>')
for dx, h in ((-44, 52), (44, 52), (0, 74)):
    A(f'<rect x="{X+dx-16}" y="{258-h}" width="32" height="{h}" fill="#f0cc86" stroke="#a87a3a" stroke-width="1.4"/>')
    A(f'<path d="M{X+dx-18} {258-h} L{X+dx} {258-h-22} L{X+dx+18} {258-h} Z" fill="#e2b468" stroke="#a87a3a" stroke-width="1.4"/>')
A(f'<path d="M{X-10} 258 v-18 a10 10 0 0 1 20 0 v18 Z" fill="#8a5a24"/>')
A(f'<line x1="{X}" y1="162" x2="{X}" y2="138" stroke="#5a3a1a" stroke-width="2"/>')
A(f'<path class="ws-wave" style="transform-origin:{X}px 140px" d="M{X} 138 h22 l-6 7 l6 7 h-22 Z" fill="{RED}"/>')
for dx in (-44, 0, 44):
    A(f'<rect x="{X+dx-4}" y="{238 if dx else 222}" width="8" height="10" rx="4" fill="#5a3a1a" opacity=".55"/>')
s.shadow(X, 70, 262)

# beach ball, seagull, shells
A('<g class="ws-bob" style="animation-duration:1.4s"><circle cx="190" cy="236" r="18" fill="#fff"/>'
  '<path d="M190 218 A18 18 0 0 1 208 236 L190 236 Z" fill="#c8212b"/><path d="M190 254 A18 18 0 0 1 172 236 L190 236 Z" fill="#1f7f86"/>'
  '<path d="M172 236 A18 18 0 0 1 190 218 L190 236 Z" fill="#e7b43c"/><circle cx="190" cy="236" r="18" fill="none" stroke="#2a2a2a" stroke-width="1"/>'
  '<circle cx="184" cy="228" r="4" fill="#fff" opacity=".6"/></g>')
s.shadow(190, 16, 262, .2)
A('<g class="ws-bob" style="animation-duration:2.2s"><path d="M226 74 q14 -14 26 0 q12 -14 26 0" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/>'
  '<path d="M226 74 q14 -14 26 0 q12 -14 26 0" fill="none" stroke="#2a3040" stroke-width="1" stroke-linecap="round"/></g>')
A('<g class="ws-bob" style="animation-duration:2.8s;animation-delay:-1s"><path d="M380 104 q9 -9 17 0 q8 -9 17 0" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/></g>')
for x, y, c in ((380, 264, PINK), (560, 258, '#fff1d6'), (612, 268, PINK)):
    A(f'<path d="M{x-8} {y} a8 8 0 0 1 16 0 Z" fill="{c}" stroke="#b07a5a" stroke-width="1"/>'
      f'<path d="M{x} {y} l-5 -6 M{x} {y} l0 -8 M{x} {y} l5 -6" stroke="#b07a5a" stroke-width=".8"/>')
s.footlights()
s.save('assets/themes/beach/world.svg')
