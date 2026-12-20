"""Christmas miniature (assets/themes/christmas/world.svg): a lit tree with a
star, ornaments and tinsel, presents underneath, a wreath, Santa's sleigh,
falling snow and a snowy floor.
Run: python3 tools/themes/christmas_world.py"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from scene import Scene, RED, RED_D, CREAM, GOLD, GOLD_L, TEAL, NAVY

s = Scene('xm', 'A miniature Christmas scene: lit tree with a star, presents, a wreath, a red sleigh and falling snow', seed=25)
A, u = s.A, s.u
s.defs('''<linearGradient id="xm-pine" x1="0" x2="1"><stop offset="0" stop-color="#0f4a24"/><stop offset=".5" stop-color="#2a8a3e"/><stop offset="1" stop-color="#0c3c1c"/></linearGradient>
<linearGradient id="xm-sleigh" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#e83a40"/><stop offset="1" stop-color="#8e1219"/></linearGradient>''')

# falling snow
for k in range(46):
    x, y, r = random.uniform(10, 670), random.uniform(8, 220), random.uniform(1.2, 3)
    A(f'<circle class="ws-bob" style="animation-duration:{random.uniform(1.6,3.4):.1f}s;animation-delay:-{random.uniform(0,3):.1f}s" cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#fff" opacity=".8"/>')

s.floor('#ffffff', '#dfe8f2', '#93a6bf', rim='#4a5a72')

# the tree (centre)
X = 340
for k, (w, y0, y1) in enumerate(((120, 250, 186), (100, 204, 140), (78, 160, 98), (54, 116, 62))):
    A(f'<path d="M{X-w} {y0} Q{X} {y0+10} {X+w} {y0} L{X} {y1-14} Z" fill="url(#xm-pine)" stroke="#0a2e14" stroke-width="1.4"/>')
    A(f'<path d="M{X-w+8} {y0-4} Q{X} {y0+6} {X+w-8} {y0-4}" fill="none" stroke="#fff" stroke-width="3" opacity=".7"/>')
A(f'<rect x="{X-12}" y="248" width="24" height="16" fill="#6a3c14"/>')
# tinsel garlands and ornament lights
for (x0, y0, x1, y1) in ((X-92, 226, X+92, 210), (X-70, 180, X+70, 166), (X-50, 136, X+50, 124)):
    A(f'<path d="M{x0} {y0} Q{X} {(y0+y1)/2+20} {x1} {y1}" fill="none" stroke="#ffe08a" stroke-width="2.4" stroke-dasharray="3 2"/>')
for (x, y, c) in ((X-60, 238, RED), (X+40, 232, GOLD_L), (X-24, 206, '#56b7b0'), (X+66, 196, RED), (X-50, 170, GOLD_L),
                  (X+20, 160, '#f29bb8'), (X-14, 118, RED), (X+30, 126, '#56b7b0'), (X+6, 88, GOLD_L), (X-80, 214, '#56b7b0'), (X+90, 232, '#f29bb8')):
    s.bulb(x, y, 4.2, c)
# star
pts = ' '.join(f'{X + (20 if i % 2 == 0 else 8) * math.cos(-math.pi/2 + i*math.pi/5):.1f},{44 + (20 if i % 2 == 0 else 8) * math.sin(-math.pi/2 + i*math.pi/5):.1f}' for i in range(10))
A(f'<g class="ws-spin" style="--cx:{X}px;--cy:44px;animation-duration:30s"><circle cx="{X}" cy="44" r="34" fill="{u("halo")}"/></g>')
A(f'<polygon points="{pts}" fill="{u("brass")}" stroke="#8a5a14" stroke-width="1.2"/>')
s.shadow(X, 120, 264)

# presents under the tree
for (x, w, h, c, rib) in ((X-110, 40, 30, RED, GOLD_L), (X-64, 30, 22, '#1f7f86', '#fff'), (X+56, 36, 26, GOLD, RED), (X+98, 44, 34, '#25335e', GOLD_L)):
    A(f'<rect x="{x}" y="{262-h}" width="{w}" height="{h}" fill="{c}" stroke="#2a1608" stroke-width="1"/>'
      f'<rect x="{x+w/2-3}" y="{262-h}" width="6" height="{h}" fill="{rib}"/><rect x="{x}" y="{262-h*0.6:.0f}" width="{w}" height="5" fill="{rib}"/>'
      f'<path d="M{x+w/2} {262-h} q-10 -10 -12 0 q2 6 12 0 q10 -10 12 0 q-2 6 -12 0" fill="{rib}"/>')

# wreath (left)
A('<circle cx="110" cy="150" r="40" fill="none" stroke="#1f6a30" stroke-width="20"/>')
for k in range(18):
    a = 2 * math.pi * k / 18
    A(f'<circle cx="{110+40*math.cos(a):.1f}" cy="{150+40*math.sin(a):.1f}" r="7" fill="#2a8a3e"/>')
for k in range(6):
    a = 2 * math.pi * k / 6 + .4
    A(f'<circle cx="{110+42*math.cos(a):.1f}" cy="{150+42*math.sin(a):.1f}" r="4" fill="#d81e28"/>')
A('<path d="M110 192 l-20 22 l14 -2 l6 10 Z M110 192 l20 22 l-14 -2 l-6 10 Z" fill="#c8212b"/><circle cx="110" cy="192" r="7" fill="#c8212b" stroke="#7d0f14"/>')
A('<line x1="110" y1="110" x2="110" y2="70" stroke="#8a5a14" stroke-width="2"/>')

# sleigh (right), rocking gently
A('<g class="ws-rock" style="transform-origin:560px 240px">')
A('<path d="M500 250 h130 q20 0 22 -16 M516 250 v-12 M610 250 v-12" fill="none" stroke="url(#xm-brassH)" stroke-width="4" stroke-linecap="round"/>'.replace('xm-brassH', 'xm-brassH'))
A('<path d="M506 238 L512 190 Q520 172 540 182 L600 182 Q630 180 636 200 L640 238 Z" fill="url(#xm-sleigh)" stroke="#5a0a10" stroke-width="1.6"/>')
A('<path d="M520 212 h108" stroke="#ffe08a" stroke-width="3"/><path d="M512 190 q-14 -6 -10 -20" fill="none" stroke="#e7b43c" stroke-width="4" stroke-linecap="round"/>')
for (x, c) in ((548, '#1f7f86'), (578, GOLD), (604, '#f29bb8')):
    A(f'<rect x="{x-12}" y="160" width="24" height="24" fill="{c}" stroke="#2a1608"/><rect x="{x-2}" y="160" width="4" height="24" fill="#fff"/>')
A('</g>')
s.shadow(570, 70, 262)
s.strand(8, 30, 340, 26, 22, n=34, color=None)
s.strand(340, 26, 672, 30, 22, n=34)
s.footlights()
s.save('assets/themes/christmas/world.svg')
