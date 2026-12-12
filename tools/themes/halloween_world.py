"""Halloween miniature (assets/themes/halloween/world.svg): a crooked haunted
house with glowing windows under a big moon, a bare tree with a cobweb and
bats, a floating ghost, a witch crossing the moon, tombstones, a picket fence
and grinning jack-o'-lanterns, with strings of orange lights.
Run: python3 tools/themes/halloween_world.py"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from scene import Scene, RED, RED_D, CREAM, GOLD, GOLD_L, TEAL, NAVY

s = Scene('hw', 'A miniature Halloween scene: haunted house, big moon, bare tree with bats, ghost, tombstones and jack-o-lanterns', seed=55)
A, u = s.A, s.u
s.defs('''<radialGradient id="hw-moon" cx="40%" cy="40%" r="60%"><stop offset="0" stop-color="#fffbe0"/><stop offset=".7" stop-color="#f6d77a"/><stop offset="1" stop-color="#e0a83a"/></radialGradient>
<linearGradient id="hw-house" x1="0" x2="1"><stop offset="0" stop-color="#1a1428"/><stop offset=".5" stop-color="#3a2a4a"/><stop offset="1" stop-color="#1a1428"/></linearGradient>
<radialGradient id="hw-pump" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#ffc060"/><stop offset=".6" stop-color="#e8701a"/><stop offset="1" stop-color="#8a3a08"/></radialGradient>
<radialGradient id="hw-win" cx="50%" cy="60%" r="70%"><stop offset="0" stop-color="#fff3b0"/><stop offset=".6" stop-color="#ffb43a"/><stop offset="1" stop-color="#b85a10"/></radialGradient>
<linearGradient id="hw-stone" x1="0" x2="1"><stop offset="0" stop-color="#6a6a78"/><stop offset=".5" stop-color="#a0a0ac"/><stop offset="1" stop-color="#5a5a66"/></linearGradient>''')

s.floor('#4a5a3a', '#2e3a26', '#141a10', rim='#0e1208')
A('<path d="M330 300 Q360 262 340 236" fill="none" stroke="#8a7a5a" stroke-width="14" opacity=".55" stroke-linecap="round"/>')

# big moon with witch silhouette crossing it
A('<circle cx="430" cy="78" r="58" fill="#fff3b0" opacity=".2"/><circle cx="430" cy="78" r="44" fill="url(#hw-moon)"/>')
A('<circle cx="414" cy="66" r="7" fill="#e8c46a" opacity=".5"/><circle cx="444" cy="94" r="5" fill="#e8c46a" opacity=".5"/>')
A('<g class="ws-bob" style="animation-duration:2.6s"><g transform="translate(412 70)">'
  '<line x1="-30" y1="10" x2="26" y2="2" stroke="#2a1608" stroke-width="2.4"/><path d="M-30 10 l-12 -6 l2 8 l-4 6 Z" fill="#3a2410"/>'
  '<path d="M-2 4 q4 -10 10 -10 l-4 -16 l12 14 q-2 8 -8 12 Z" fill="#111"/><path d="M-8 -6 l14 -2 l-6 -16 Z" fill="#111"/>'
  '<path d="M0 6 q-6 8 -14 4" fill="none" stroke="#111" stroke-width="3"/></g></g>')

# haunted house (centre right)
HX = 410
A(f'<path d="M{HX-74} 252 L{HX-74} 156 L{HX-40} 120 L{HX-6} 156 L{HX-6} 252 Z" fill="url(#hw-house)" stroke="#0c0812" stroke-width="1.5"/>')
A(f'<path d="M{HX-10} 252 L{HX-10} 172 L{HX+70} 168 L{HX+76} 252 Z" fill="url(#hw-house)" stroke="#0c0812" stroke-width="1.5"/>')
A(f'<path d="M{HX-16} 176 L{HX+30} 132 L{HX+82} 172 Z" fill="#241a34" stroke="#0c0812" stroke-width="1.5"/>')
A(f'<path d="M{HX-82} 160 L{HX-40} 104 L{HX+2} 160 Z" fill="#241a34" stroke="#0c0812" stroke-width="1.5"/>')
A(f'<rect x="{HX+40}" y="120" width="18" height="40" fill="url(#hw-house)" stroke="#0c0812" stroke-width="1.2"/><path d="M{HX+36} 122 L{HX+49} 96 L{HX+62} 122 Z" fill="#241a34"/>')
A(f'<path d="M{HX-40} 104 l0 -14 l12 5 l-12 4" fill="#c8212b"/>')
for (x, y, w, h) in ((HX-56, 168, 14, 18), (HX-28, 168, 14, 18), (HX-56, 208, 14, 18), (HX+8, 190, 18, 20), (HX+44, 190, 18, 20), (HX+45, 130, 8, 12)):
    A(f'<g class="ws-flicker" style="transform-origin:{x+w/2}px {y+h/2}px;animation-duration:{1.6+random.random():.1f}s"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#hw-win)"/></g>')
    A(f'<path d="M{x+w/2} {y} v{h} M{x} {y+h/2} h{w}" stroke="#1a1428" stroke-width="1.6"/>')
A(f'<path d="M{HX-30} 252 L{HX-30} 222 Q{HX-21} 212 {HX-12} 222 L{HX-12} 252 Z" fill="url(#hw-win)" stroke="#0c0812" stroke-width="1.2"/>')
s.shadow(HX, 100, 262, .4)

# bare tree (left) with cobweb and bats
TX = 170
A(f'<path d="M{TX-12} 256 Q{TX-6} 200 {TX-2} 150 Q{TX-30} 120 {TX-64} 110 M{TX-2} 150 Q{TX+20} 120 {TX+60} 104 M{TX-2} 170 Q{TX-40} 160 {TX-70} 160 M{TX+4} 180 Q{TX+30} 166 {TX+52} 170 M{TX-2} 150 Q{TX} 110 {TX-8} 80 M{TX+40} 112 q10 -14 24 -16 M{TX-50} 114 q-6 -14 -18 -16" fill="none" stroke="#2a1a10" stroke-width="7" stroke-linecap="round"/>')
A(f'<path d="M{TX-16} 256 Q{TX-8} 200 {TX-4} 150 L{TX+4} 150 Q{TX+6} 200 {TX+10} 256 Z" fill="#3a2414"/>')
# cobweb in the fork of the branches
cx, cy = TX + 22, 124
for a in range(0, 100, 20):
    r = math.radians(200 + a)
    A(f'<line x1="{cx}" y1="{cy}" x2="{cx + 34*math.cos(r):.1f}" y2="{cy + 34*math.sin(r):.1f}" stroke="#e8e8f0" stroke-width=".8" opacity=".7"/>')
for rr in (10, 18, 26, 34):
    pts = ' '.join(f'{cx + rr*math.cos(math.radians(200+a)):.1f},{cy + rr*math.sin(math.radians(200+a)):.1f}' for a in range(0, 81, 20))
    A(f'<polyline points="{pts}" fill="none" stroke="#e8e8f0" stroke-width=".7" opacity=".6"/>')
A(f'<circle cx="{cx-14}" cy="{cy-4}" r="3" fill="#111"/><line x1="{cx-14}" y1="{cy-4}" x2="{cx-14}" y2="{cy-20}" stroke="#ddd" stroke-width=".6"/>')
for (x, y, d) in ((250, 60, 0), (300, 90, .6), (520, 130, 1.1), (110, 70, 1.6)):
    A(f'<path class="ws-bob" style="animation-delay:-{d}s;animation-duration:1.3s" d="M{x} {y} q-8 -8 -16 -2 q4 2 4 6 q4 -3 8 -1 q2 -4 4 -4 q2 0 4 4 q4 -2 8 1 q0 -4 4 -6 q-8 -6 -16 2 Z" fill="#111"/>')

# floating ghost
A('<g class="ws-bob" style="animation-duration:2s"><path d="M268 150 q0 -26 22 -26 q22 0 22 26 l0 30 q-5 -6 -9 0 q-4 -6 -9 0 q-4 -6 -8 0 q-4 -6 -9 0 q-5 -6 -9 0 Z" fill="#f4f4fa" opacity=".92"/>'
  '<ellipse cx="282" cy="146" rx="3" ry="5" fill="#1a1428"/><ellipse cx="298" cy="146" rx="3" ry="5" fill="#1a1428"/><ellipse cx="290" cy="160" rx="4" ry="5" fill="#1a1428"/></g>')

# tombstones and fence
for (x, w, h, t) in ((80, 26, 30, 'RIP'), (116, 20, 24, ''), (250, 24, 28, 'RIP')):
    A(f'<path d="M{x-w/2} 256 L{x-w/2} {256-h+w/2} Q{x} {256-h-w/4} {x+w/2} {256-h+w/2} L{x+w/2} 256 Z" fill="url(#hw-stone)" stroke="#3a3a44" stroke-width="1"/>')
    if t:
        A(f'<text x="{x}" y="{256-h/2+2}" text-anchor="middle" font-family="Georgia, serif" font-weight="700" font-size="8" fill="#3a3a44">{t}</text>')
for k in range(10):
    x = 506 + k * 16
    A(f'<path d="M{x} 256 v-26 l4 -6 l4 6 v26 Z" fill="#e8e0d0" stroke="#8a8070" stroke-width=".8"/>')
A('<path d="M500 236 H664 M500 248 H664" stroke="#d8d0c0" stroke-width="3"/>')

# jack-o'-lanterns
def pumpkin(x, y, r, d):
    A(f'<ellipse cx="{x}" cy="{y}" rx="{r*1.25:.1f}" ry="{r:.1f}" fill="url(#hw-pump)" stroke="#7a2e06" stroke-width="1.2"/>')
    A(f'<path d="M{x-r*.45:.1f} {y-r*.9:.1f} Q{x-r*.6:.1f} {y:.1f} {x-r*.45:.1f} {y+r*.9:.1f} M{x+r*.45:.1f} {y-r*.9:.1f} Q{x+r*.6:.1f} {y:.1f} {x+r*.45:.1f} {y+r*.9:.1f}" fill="none" stroke="#b8500e" stroke-width="1.2"/>')
    A(f'<rect x="{x-2}" y="{y-r-6:.1f}" width="4" height="8" rx="1" fill="#3a5a1a"/>')
    A(f'<g class="ws-flicker" style="transform-origin:{x}px {y}px;animation-delay:-{d}s">'
      f'<path d="M{x-r*.55:.1f} {y-r*.25:.1f} l{r*.2:.1f} {-r*.3:.1f} l{r*.2:.1f} {r*.3:.1f} Z M{x+r*.15:.1f} {y-r*.25:.1f} l{r*.2:.1f} {-r*.3:.1f} l{r*.2:.1f} {r*.3:.1f} Z" fill="#fff0a0"/>'
      f'<path d="M{x-r*.6:.1f} {y+r*.15:.1f} Q{x:.1f} {y+r*.75:.1f} {x+r*.6:.1f} {y+r*.15:.1f} l{-r*.15:.1f} {r*.15:.1f} l{-r*.15:.1f} {-r*.12:.1f} l{-r*.15:.1f} {r*.15:.1f} l{-r*.15:.1f} {-r*.12:.1f} l{-r*.15:.1f} {r*.15:.1f} Z" fill="#fff0a0"/></g>')
pumpkin(300, 246, 14, 0)
pumpkin(334, 250, 10, .4)
pumpkin(470, 248, 12, .8)
pumpkin(56, 250, 11, 1.1)
pumpkin(612, 250, 10, .3)

# strings of orange lights
s.strand(170, 104, 336, 160, 30, n=26, color='#ffa030')
s.strand(484, 168, 670, 120, 24, n=26, color='#ffa030')
s.footlights()
s.save('assets/themes/halloween/world.svg')
