"""Birthday miniature (assets/themes/birthday/world.svg): a tiered cake with
flickering candles, floating balloons, a pile of wrapped gifts, party hats,
bunting, string lights and confetti.
Run: python3 tools/themes/birthday_world.py"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from scene import Scene, RED, RED_D, CREAM, GOLD, GOLD_L, TEAL, NAVY, PINK

s = Scene('bd', 'A miniature birthday party: tiered cake with candles, balloons, wrapped gifts, party hats, bunting and confetti', seed=88)
A, u = s.A, s.u
s.defs('''<linearGradient id="bd-cake" x1="0" x2="1"><stop offset="0" stop-color="#e08aa8"/><stop offset=".4" stop-color="#ffd4e2"/><stop offset="1" stop-color="#d07898"/></linearGradient>
<linearGradient id="bd-cake2" x1="0" x2="1"><stop offset="0" stop-color="#d8c4a0"/><stop offset=".4" stop-color="#fff6e4"/><stop offset="1" stop-color="#c8b48e"/></linearGradient>''')

s.bunting(16, 34, 340, 30, 34, n=14)
s.bunting(340, 30, 664, 34, 34, n=14, colors=(PINK, TEAL, GOLD, RED))
for k in range(40):
    x, y = random.uniform(20, 660), random.uniform(60, 230)
    c = random.choice((RED, GOLD_L, TEAL, PINK, '#c86ad8', '#fff'))
    A(f'<rect class="ws-bob" style="animation-duration:{random.uniform(1.2,2.6):.1f}s;animation-delay:-{random.uniform(0,2):.1f}s" x="{x:.0f}" y="{y:.0f}" width="5" height="3" fill="{c}" transform="rotate({random.randint(0,90)} {x:.0f} {y:.0f})"/>')
s.floor('#c98a4a', '#9a5a26', '#5a2e10', rim='#3a1a08')

# balloons on strings (left and right)
for (x, y, c, d) in ((96, 92, RED, 0), (136, 72, TEAL, .6), (70, 128, GOLD, 1.2), (560, 80, PINK, .3), (604, 104, '#c86ad8', .9), (630, 66, GOLD, 1.5)):
    base = 244 if x < 300 else 240
    A(f'<g class="ws-bob" style="animation-duration:2.4s;animation-delay:-{d}s"><path d="M{x} {y+30} Q{x+10} {(y+base)/2:.0f} {x - 6 if x < 300 else x + 6} {base}" fill="none" stroke="#efe6d2" stroke-width="1.2"/>'
      f'<ellipse cx="{x}" cy="{y}" rx="22" ry="27" fill="{c}"/><path d="M{x-4} {y+27} l4 6 l4 -6 Z" fill="{c}"/><ellipse cx="{x-8}" cy="{y-10}" rx="5" ry="8" fill="#fff" opacity=".45"/></g>')
A('<rect x="56" y="240" width="96" height="14" rx="3" fill="#7a4a24" opacity=".6"/>')

# the cake (centre)
X = 340
A(f'<ellipse cx="{X}" cy="254" rx="96" ry="14" fill="#f4f6fa" stroke="#a8acb8"/>')
A(f'<path d="M{X-80} 252 V200 H{X+80} V252 Z" fill="url(#bd-cake)" stroke="#a04a68" stroke-width="1.2"/><ellipse cx="{X}" cy="252" rx="80" ry="8" fill="#e08aa8"/><ellipse cx="{X}" cy="200" rx="80" ry="10" fill="#ffe4ee"/>')
A(f'<path d="M{X-80} 202 ' + ' '.join(f'q5 {10 if i % 2 == 0 else 6} 10 0' for i in range(16)) + '" fill="#fff6fa" stroke="#e8b4c8" stroke-width=".8"/>')
A(f'<path d="M{X-54} 200 V152 H{X+54} V200 Z" fill="url(#bd-cake2)" stroke="#a8946e" stroke-width="1.2"/><ellipse cx="{X}" cy="152" rx="54" ry="8" fill="#fffaf0"/>')
for i in range(9):
    A(f'<circle cx="{X-48 + i*12}" cy="178" r="3" fill="{(RED, TEAL, GOLD)[i % 3]}"/>')
for i, dx in enumerate((-36, -18, 0, 18, 36)):
    c = (RED, TEAL, GOLD, PINK, '#c86ad8')[i]
    A(f'<rect x="{X+dx-3}" y="122" width="6" height="30" fill="{c}" stroke="#2a1608" stroke-width=".6"/><path d="M{X+dx-3} 128 l6 -3 M{X+dx-3} 138 l6 -3" stroke="#fff" stroke-width="1.4"/>')
    s.flame(X + dx, 122, .55, i * .23)
s.shadow(X, 100, 264)

# gifts (right of the cake)
for (x, w, h, c, rib) in ((452, 46, 40, TEAL, GOLD_L), (500, 36, 28, RED, '#fff'), (470, 30, 22, GOLD, RED)):
    y = 258 if x != 470 else 218
    A(f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{c}" stroke="#2a1608" stroke-width="1"/><rect x="{x+w/2-3}" y="{y-h}" width="6" height="{h}" fill="{rib}"/>'
      f'<rect x="{x}" y="{y-h*.6:.0f}" width="{w}" height="5" fill="{rib}"/><path d="M{x+w/2} {y-h} q-10 -10 -12 0 q2 6 12 0 q10 -10 12 0 q-2 6 -12 0" fill="{rib}"/>')
s.shadow(482, 44, 262)

# party hats (left of the cake)
for (x, c, s2) in ((206, '#c86ad8', 1), (246, TEAL, .8)):
    A(f'<g class="ws-rock" style="transform-origin:{x}px 254px"><path d="M{x-18*s2:.0f} 254 L{x} {254-52*s2:.0f} L{x+18*s2:.0f} 254 Z" fill="{c}" stroke="#2a1608" stroke-width="1"/>'
      f'<path d="M{x-12*s2:.0f} {254-18*s2:.0f} L{x+12*s2:.0f} {254-18*s2:.0f} M{x-6*s2:.0f} {254-36*s2:.0f} L{x+6*s2:.0f} {254-36*s2:.0f}" stroke="#ffe08a" stroke-width="3"/>'
      f'<circle cx="{x}" cy="{254-54*s2:.0f}" r="{6*s2:.0f}" fill="{GOLD_L}"/></g>')
s.footlights()
s.save('assets/themes/birthday/world.svg')
