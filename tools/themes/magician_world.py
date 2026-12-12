"""Magician miniature (assets/themes/magician/world.svg): a little magic-show
stage with velvet drapes and a bulb-lit MAGIC marquee, a draped table with a
top hat and a rabbit popping out, a wand with a twinkling star, a fan of
floating playing cards, a glowing crystal ball and a spotlight.
Run: python3 tools/themes/magician_world.py"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from scene import Scene, RED, RED_D, CREAM, GOLD, GOLD_L, TEAL, NAVY

s = Scene('mg', 'A miniature magic show: velvet stage, MAGIC marquee, top hat with rabbit, wand, floating cards and crystal ball', seed=44)
A, u = s.A, s.u
s.defs('''<linearGradient id="mg-velvet" x1="0" x2="1"><stop offset="0" stop-color="#5a0a12"/><stop offset=".3" stop-color="#b3162a"/><stop offset=".55" stop-color="#7d0c18"/><stop offset=".8" stop-color="#c41e32"/><stop offset="1" stop-color="#5a0a12"/></linearGradient>
<linearGradient id="mg-back" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#2a1040"/><stop offset="1" stop-color="#4a1a3a"/></linearGradient>
<linearGradient id="mg-hat" x1="0" x2="1"><stop offset="0" stop-color="#0c0c12"/><stop offset=".45" stop-color="#3a3a48"/><stop offset="1" stop-color="#0c0c12"/></linearGradient>
<radialGradient id="mg-ball" cx="38%" cy="32%" r="70%"><stop offset="0" stop-color="#ffffff"/><stop offset=".3" stop-color="#c9b6ff"/><stop offset=".75" stop-color="#6a3cc8"/><stop offset="1" stop-color="#2a1060"/></radialGradient>
<linearGradient id="mg-beam" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#fff6d0" stop-opacity=".55"/><stop offset="1" stop-color="#fff6d0" stop-opacity="0"/></linearGradient>''')

s.floor('#a86a34', '#7a4420', '#3e1e0a', rim='#2a1206')
# stage boards
for k in range(9):
    A(f'<path d="M{40+k*75} 300 L{150+k*48} 236" stroke="#5a2e12" stroke-width="1.2" opacity=".6"/>')

# backdrop wall (deep purple) inside the proscenium, with stars
A('<path d="M120 252 L120 70 Q340 40 560 70 L560 252 Z" fill="url(#mg-back)"/>')
for (x, y) in ((170, 110), (230, 90), (300, 120), (380, 96), (450, 118), (510, 92), (200, 170), (480, 170)):
    A(f'<path d="M{x} {y-6} l1.6 4.4 l4.4 1.6 l-4.4 1.6 l-1.6 4.4 l-1.6 -4.4 l-4.4 -1.6 l4.4 -1.6 Z" fill="#ffe08a" opacity=".8"/>')

# spotlight beam onto the table
A('<path d="M520 40 L300 250 L420 252 Z" fill="url(#mg-beam)"/>')
A('<ellipse cx="350" cy="250" rx="80" ry="12" fill="#fff6d0" opacity=".25"/>')

# velvet drapes left and right, tied back with gold rope
for side in (-1, 1):
    x0 = 340 + side * 230
    xin = 340 + side * 150
    A(f'<path d="M{x0} 40 L{x0} 256 L{x0 - side*24} 256 Q{xin} 170 {x0 - side*58} 130 Q{xin - side*10} 80 {xin} 46 Z" fill="url(#mg-velvet)" stroke="#3a0408" stroke-width="1.2"/>')
    A(f'<path d="M{x0 - side*70} 132 q{side*16} 6 {side*30} -4" fill="none" stroke="url(#mg-brassH)" stroke-width="4"/>')
    A(f'<circle cx="{x0 - side*40}" cy="128" r="4" fill="url(#mg-brass)"/><path d="M{x0 - side*40} 132 l-3 12 h6 Z" fill="{GOLD}"/>')

# marquee header with bulbs and MAGIC lettering
A('<path d="M110 40 Q340 6 570 40 L570 66 Q340 34 110 66 Z" fill="#7d0c18" stroke="url(#mg-brassH)" stroke-width="3"/>')
for k in range(16):
    t = k / 15
    x = 116 + t * 448
    y = 40 - 34 * 4 * t * (1 - t) * 0.82 + 6
    s.bulb(x, y, 2.8)
A('<rect x="282" y="34" width="116" height="30" rx="6" fill="#1a0e28" stroke="url(#mg-brassH)" stroke-width="2.5"/>')
A('<text x="340" y="56" text-anchor="middle" font-family="Georgia, serif" font-weight="700" font-size="20" fill="#ffe08a" letter-spacing="4">MAGIC</text>')

# floating fan of playing cards (left), each bobbing
suits = [('A', '♠', '#111'), ('K', '♥', RED), ('Q', '♣', '#111'), ('J', '♦', RED), ('7', '♥', RED)]
for i, (rank, suit, col) in enumerate(suits):
    x = 180 + i * 22
    y = 150 - 14 * math.sin(math.pi * i / 4)
    rot = -24 + i * 12
    A(f'<g class="ws-bob" style="animation-delay:-{i*0.4:.1f}s;animation-duration:2.4s"><g transform="rotate({rot} {x} {y})">'
      f'<rect x="{x-13}" y="{y-18}" width="26" height="36" rx="3" fill="#fffaf0" stroke="#b8a070" stroke-width="1"/>'
      f'<text x="{x-8}" y="{y-6}" font-family="Georgia, serif" font-weight="700" font-size="9" fill="{col}">{rank}</text>'
      f'<text x="{x}" y="{y+8}" text-anchor="middle" font-family="Georgia, serif" font-size="14" fill="{col}">{suit}</text></g></g>')

# table with a draped cloth
TX = 350
A(f'<rect x="{TX-6}" y="210" width="12" height="44" fill="url(#mg-brassH)"/>')
A(f'<ellipse cx="{TX}" cy="254" rx="34" ry="6" fill="url(#mg-brass)"/>')
A(f'<path d="M{TX-70} 196 L{TX+70} 196 L{TX+76} 236 Q{TX+40} 228 {TX+20} 240 Q{TX} 228 {TX-20} 240 Q{TX-40} 228 {TX-76} 236 Z" fill="{NAVY}" stroke="url(#mg-brassH)" stroke-width="2"/>')
for k in range(7):
    A(f'<path d="M{TX-66+k*22} 200 l4 6 l4 -6" fill="none" stroke="{GOLD}" stroke-width="1"/>')
A(f'<ellipse cx="{TX}" cy="196" rx="72" ry="8" fill="#35458a" stroke="url(#mg-brassH)" stroke-width="2"/>')

# top hat upside down on the table, rabbit popping out of it
A(f'<path d="M{TX-26} 174 L{TX-24} 196 L{TX+24} 196 L{TX+26} 174 Z" fill="url(#mg-hat)" stroke="#000" stroke-width="1"/>')
A(f'<path d="M{TX-25} 184 L{TX+25} 184 L{TX+24.5} 190 L{TX-24.5} 190 Z" fill="{RED}"/>')
A(f'<ellipse cx="{TX}" cy="174" rx="40" ry="8" fill="url(#mg-hat)" stroke="#000" stroke-width="1"/>')
A(f'<ellipse cx="{TX}" cy="173" rx="27" ry="5" fill="#050508"/>')
A(f'<g class="ws-bob" style="animation-duration:1.4s">'
  f'<ellipse cx="{TX-8}" cy="124" rx="6" ry="20" fill="#fffaf2" stroke="#c9b8a0" stroke-width="1" transform="rotate(-12 {TX-8} 124)"/>'
  f'<ellipse cx="{TX+8}" cy="124" rx="6" ry="20" fill="#fffaf2" stroke="#c9b8a0" stroke-width="1" transform="rotate(12 {TX+8} 124)"/>'
  f'<ellipse cx="{TX-8}" cy="126" rx="2.6" ry="13" fill="#f4b6c6" transform="rotate(-12 {TX-8} 126)"/><ellipse cx="{TX+8}" cy="126" rx="2.6" ry="13" fill="#f4b6c6" transform="rotate(12 {TX+8} 126)"/>'
  f'<ellipse cx="{TX}" cy="152" rx="17" ry="15" fill="#fffaf2" stroke="#c9b8a0" stroke-width="1"/>'
  f'<path d="M{TX-16} 164 q16 10 32 0 l0 8 h-32 Z" fill="#fffaf2"/>'
  f'<circle cx="{TX-6}" cy="149" r="2.4" fill="#2a1608"/><circle cx="{TX+6}" cy="149" r="2.4" fill="#2a1608"/>'
  f'<ellipse cx="{TX}" cy="155" rx="3" ry="2" fill="#e88aa4"/></g>')
A(f'<path d="M{TX-40} 174 A40 8 0 0 0 {TX+40} 174" fill="none" stroke="#000" stroke-width="2.4"/>')  # front lip over the rabbit

# magic wand with a twinkling star
A(f'<g transform="rotate(-28 {TX+60} 186)"><rect x="{TX+40}" y="183" width="54" height="6" rx="2" fill="#111"/>'
  f'<rect x="{TX+86}" y="183" width="10" height="6" rx="2" fill="#fffaf0"/><rect x="{TX+38}" y="183" width="8" height="6" rx="2" fill="#fffaf0"/></g>')
A(f'<g class="ws-spin" style="--cx:{TX+96}px;--cy:146px;animation-duration:8s"><path d="M{TX+96} 134 l3.5 8.5 l8.5 3.5 l-8.5 3.5 l-3.5 8.5 l-3.5 -8.5 l-8.5 -3.5 l8.5 -3.5 Z" fill="#ffe9a0"/></g>')
for (x, y) in ((TX + 110, 132), (TX + 82, 128), (TX + 118, 156)):
    s.bulb(x, y, 1.8, '#fff6d0')

# crystal ball on a brass stand (right)
BX = 478
A(f'<path d="M{BX-18} 252 L{BX-10} 226 L{BX+10} 226 L{BX+18} 252 Z" fill="url(#mg-brass)" stroke="#5a3510" stroke-width="1"/>')
A(f'<g class="ws-flicker" style="transform-origin:{BX}px 206px;animation-duration:2.2s"><circle cx="{BX}" cy="206" r="34" fill="#a080ff" opacity=".25" filter="url(#mg-blur)"/></g>')
A(f'<circle cx="{BX}" cy="206" r="22" fill="url(#mg-ball)" stroke="#e8dcff" stroke-width="1"/>')
A(f'<ellipse cx="{BX-7}" cy="198" rx="6" ry="4" fill="#fff" opacity=".7"/>')

# candles at the footlights' corners and twinkling stage sparkles
for (cx, d) in ((150, 0), (530, .5)):
    A(f'<rect x="{cx-5}" y="232" width="10" height="24" fill="#f7ecd2" stroke="#c9b8a0" stroke-width="1"/>')
    s.flame(cx, 232, .55, d)
for (x, y) in ((260, 210), (420, 150), (300, 100), (400, 220), (230, 236)):
    s.bulb(x, y, 1.6, '#fff6d0')
s.footlights()
s.save('assets/themes/magician/world.svg')
