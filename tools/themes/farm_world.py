"""Farm miniature (assets/themes/farm/world.svg): a red barn and silo, a
green tractor with turning wheels, hay bales, a cow, a chicken, a wooden
fence, rows of crops and a sun.
Run: python3 tools/themes/farm_world.py"""
import math, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from scene import Scene, RED, RED_D, CREAM, GOLD, GOLD_L, TEAL, NAVY

s = Scene('fm', 'A miniature farm: red barn and silo, green tractor, hay bales, a cow, a chicken and a fence', seed=33)
A, u = s.A, s.u
s.defs('''<linearGradient id="fm-barn" x1="0" x2="1"><stop offset="0" stop-color="#8e1219"/><stop offset=".45" stop-color="#d8303a"/><stop offset="1" stop-color="#7a0f14"/></linearGradient>
<linearGradient id="fm-silo" x1="0" x2="1"><stop offset="0" stop-color="#7a808a"/><stop offset=".4" stop-color="#e8ecf2"/><stop offset="1" stop-color="#6a707a"/></linearGradient>
<linearGradient id="fm-hay" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#f4d070"/><stop offset="1" stop-color="#c8962a"/></linearGradient>
<radialGradient id="fm-sun" r="50%"><stop offset="0" stop-color="#fffbe0"/><stop offset=".6" stop-color="#ffd25a"/><stop offset="1" stop-color="#f0962a"/></radialGradient>''')

A('<g class="ws-spin" style="--cx:600px;--cy:60px;animation-duration:40s">')
for k in range(12):
    a = 2 * math.pi * k / 12
    A(f'<path d="M600 60 L{600+70*math.cos(a-.1):.1f} {60+70*math.sin(a-.1):.1f} L{600+70*math.cos(a+.1):.1f} {60+70*math.sin(a+.1):.1f} Z" fill="#ffe08a" opacity=".3"/>')
A('</g><circle cx="600" cy="60" r="28" fill="url(#fm-sun)"/>')
# rolling hills
A('<clipPath id="fm-hills"><ellipse cx="340" cy="262" rx="326" ry="130"/></clipPath><g clip-path="url(#fm-hills)">'
  '<path d="M8 220 Q140 150 280 200 T560 180 T672 200 L672 262 L8 262 Z" fill="#5aa040"/><path d="M8 232 Q200 190 380 226 T672 214 L672 262 L8 262 Z" fill="#4a8c34"/></g>')
s.floor('#8cc860', '#5a9a3a', '#2e5a1c', rim='#3a2a10')
# crop rows (front right)
for k in range(5):
    y = 252 + k * 6
    A(f'<path d="M430 {y} Q520 {y-6} 640 {y}" fill="none" stroke="#3a6a1e" stroke-width="3" stroke-dasharray="6 5"/>')

# silo and barn (left)
A('<rect x="44" y="104" width="44" height="152" fill="url(#fm-silo)" stroke="#4a4e58" stroke-width="1.4"/><path d="M44 104 Q66 76 88 104 Z" fill="#c8212b" stroke="#5a0a10"/>')
for y in range(120, 250, 18):
    A(f'<path d="M44 {y} h44" stroke="#8a909a" stroke-width="1"/>')
A('<path d="M96 256 V150 L132 112 H220 L256 150 V256 Z" fill="url(#fm-barn)" stroke="#4a0a0e" stroke-width="1.6"/>')
A('<path d="M90 152 L132 108 H220 L262 152" fill="none" stroke="#f7ecd2" stroke-width="6" stroke-linejoin="round"/>')
A('<rect x="146" y="186" width="60" height="70" fill="#7a0f14" stroke="#f7ecd2" stroke-width="5"/><path d="M146 186 L206 256 M206 186 L146 256" stroke="#f7ecd2" stroke-width="4"/>')
A('<rect x="162" y="134" width="28" height="24" fill="#3a1a08" stroke="#f7ecd2" stroke-width="4"/><path d="M168 158 q8 -12 16 0" fill="#f4d070"/>')
s.shadow(160, 110, 262)

# fence across the middle
for x in range(268, 430, 22):
    A(f'<rect x="{x}" y="214" width="7" height="40" fill="#b07a3e" stroke="#5a3a14" stroke-width="1"/>')
A('<rect x="264" y="222" width="170" height="6" fill="#c08a4a" stroke="#5a3a14" stroke-width=".8"/><rect x="264" y="238" width="170" height="6" fill="#c08a4a" stroke="#5a3a14" stroke-width=".8"/>')

# hay bales
for (x, y) in ((276, 256), (312, 256), (294, 232)):
    A(f'<rect x="{x}" y="{y-22}" width="34" height="22" rx="4" fill="url(#fm-hay)" stroke="#8a6414" stroke-width="1"/><path d="M{x+4} {y-15} h26 M{x+4} {y-7} h26" stroke="#a87a1e" stroke-width="1"/>')

# cow (behind the fence), tail swishing
CX = 390
A(f'<g class="ws-bob" style="animation-duration:2.6s"><rect x="{CX-34}" y="186" width="68" height="34" rx="14" fill="#fbf6ec" stroke="#2a2a2a" stroke-width="1.2"/>'
  f'<path d="M{CX-20} 190 q10 6 4 16 q-12 2 -10 -14 Z M{CX+12} 196 q12 -4 14 10 q-10 6 -14 -10 Z" fill="#2a2a2a"/>'
  f'<rect x="{CX-30}" y="216" width="8" height="22" fill="#fbf6ec" stroke="#2a2a2a"/><rect x="{CX+22}" y="216" width="8" height="22" fill="#fbf6ec" stroke="#2a2a2a"/>'
  f'<ellipse cx="{CX+40}" cy="190" rx="14" ry="12" fill="#fbf6ec" stroke="#2a2a2a" stroke-width="1.2"/><ellipse cx="{CX+48}" cy="196" rx="8" ry="6" fill="#f29bb8"/>'
  f'<circle cx="{CX+38}" cy="186" r="2" fill="#2a2a2a"/><path d="M{CX+30} 180 l-6 -8 M{CX+46} 180 l6 -8" stroke="#c8b070" stroke-width="3" stroke-linecap="round"/></g>')
A(f'<path class="ws-wave" style="transform-origin:{CX-34}px 194px" d="M{CX-34} 194 q-14 10 -10 26" fill="none" stroke="#2a2a2a" stroke-width="2"/>')

# tractor (front right) with turning wheels
TX = 520
A(f'<rect x="{TX-46}" y="206" width="70" height="30" rx="4" fill="#2e8a3a" stroke="#14501e" stroke-width="1.4"/>'
  f'<path d="M{TX+4} 206 V170 H{TX+42} L{TX+48} 206 Z" fill="#2e8a3a" stroke="#14501e" stroke-width="1.4"/>'
  f'<path d="M{TX+10} 176 H{TX+38} L{TX+42} 202 H{TX+10} Z" fill="#bfe6f0" opacity=".8"/>'
  f'<rect x="{TX-40}" y="190" width="6" height="18" fill="#3a3a3a"/><rect x="{TX-46}" y="230" width="100" height="8" fill="#ffd040" stroke="#8a6414"/>')
for (x, r) in ((TX-30, 16), (TX+36, 26)):
    A(f'<g class="ws-spin" style="--cx:{x}px;--cy:{258-r}px;animation-duration:3s"><circle cx="{x}" cy="{258-r}" r="{r}" fill="#2a2a2a"/>'
      f'<circle cx="{x}" cy="{258-r}" r="{r*.55:.1f}" fill="#ffd040" stroke="#8a6414"/>'
      + ''.join(f'<line x1="{x}" y1="{258-r}" x2="{x + r*.55*math.cos(a):.1f}" y2="{258-r + r*.55*math.sin(a):.1f}" stroke="#8a6414" stroke-width="2"/>' for a in (0, 2.1, 4.2)) + '</g>')
s.shadow(TX, 70, 262)

# chicken (front centre)
A('<g class="ws-rock" style="transform-origin:440px 258px"><ellipse cx="440" cy="244" rx="14" ry="11" fill="#fff8ec" stroke="#8a7a5a"/><circle cx="452" cy="232" r="7" fill="#fff8ec" stroke="#8a7a5a"/>'
  '<path d="M450 224 q3 -6 6 0 q3 -6 5 2" fill="#d81e28"/><path d="M459 232 l7 2 l-7 2 Z" fill="#f0a020"/><circle cx="454" cy="230" r="1.3" fill="#2a2a2a"/>'
  '<path d="M436 255 v6 M444 255 v6" stroke="#f0a020" stroke-width="2"/><path d="M426 240 q-8 -8 -4 -14 q6 6 10 8" fill="#fff8ec" stroke="#8a7a5a"/></g>')
s.footlights()
s.save('assets/themes/farm/world.svg')
