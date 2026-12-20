"""Jungle miniature (assets/themes/jungle/world.svg): tall trees under a leafy
canopy, swaying vines, a monkey swinging from a vine, a toucan on a branch,
a jaguar resting by a waterfall pool and big foreground leaves.
Run: python3 tools/themes/jungle_world.py"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from scene import Scene, RED, CREAM, GOLD, GOLD_L, TEAL, NAVY

s = Scene('jg', 'A miniature jungle: leafy canopy, vines, a swinging monkey, a toucan, a resting jaguar and a waterfall', seed=52)
A, u = s.A, s.u
s.defs('''<linearGradient id="jg-trunk" x1="0" x2="1"><stop offset="0" stop-color="#3a2210"/><stop offset=".5" stop-color="#7a4a24"/><stop offset="1" stop-color="#2e1a0a"/></linearGradient>
<linearGradient id="jg-fall" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#c8f4ff"/><stop offset="1" stop-color="#4ab0d0"/></linearGradient>
<radialGradient id="jg-cat" cx="40%" cy="30%" r="80%"><stop offset="0" stop-color="#ffd27a"/><stop offset="1" stop-color="#c8801e"/></radialGradient>''')

# misty backdrop trees
A('<ellipse cx="340" cy="150" rx="320" ry="140" fill="#1f5a2e" opacity=".35"/>')
# waterfall (back centre)
A('<path d="M300 80 h80 v150 h-80 Z" fill="#4a3a2a"/><path d="M314 84 h52 v150 h-52 Z" fill="url(#jg-fall)"/>')
for k in range(4):
    A(f'<path class="ws-slide" style="--slide:0px;animation:none" d="M{320+k*12} 90 v136" stroke="#fff" stroke-width="2" opacity=".6" stroke-dasharray="14 10"/>')
s.floor('#5a9a3a', '#2e6a24', '#173a12', rim='#1a2a0e')
A('<ellipse cx="340" cy="244" rx="74" ry="12" fill="#4ab0d0" stroke="#2a7a9a" stroke-width="2"/><ellipse cx="340" cy="240" rx="40" ry="5" fill="#fff" opacity=".5"/>')

# two tall trees with a canopy
for x in (120, 560):
    A(f'<path d="M{x-14} 258 C{x-8} 200 {x-12} 120 {x-4} 40 L{x+12} 40 C{x+8} 120 {x+14} 200 {x+20} 258 Z" fill="url(#jg-trunk)"/>')
for k in range(26):
    r = random.uniform(20, 34); x, y = random.uniform(10 + r, 670 - r), random.uniform(r + 4, 84)
    A(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="{random.choice(("#2e8a3a", "#3aa046", "#1f6a2a", "#4ab04a"))}"/>')
# vines hanging from the canopy
for (x, l, d) in ((180, 130, 0), (250, 100, .6), (440, 120, 1.1), (500, 90, .3)):
    A(f'<path class="ws-wave" style="transform-origin:{x}px 50px;animation-delay:-{d}s;animation-duration:2.4s" d="M{x} 50 q-10 {l/2} 0 {l}" fill="none" stroke="#3a7a2a" stroke-width="3"/>')
    for t in range(3):
        A(f'<ellipse cx="{x-4+t*3}" cy="{70+t*l/3:.0f}" rx="6" ry="3" fill="#4ab04a" transform="rotate(-30 {x-4+t*3} {70+t*l/3:.0f})"/>')

# monkey swinging on a vine (left)
A('<g class="ws-rock" style="transform-origin:220px 40px;animation-duration:2.2s">')
A('<path d="M220 40 L222 130" stroke="#3a7a2a" stroke-width="3"/>')
A('<path d="M222 132 q-14 -6 -18 6" fill="none" stroke="#7a4a24" stroke-width="5" stroke-linecap="round"/>')
A('<ellipse cx="214" cy="160" rx="14" ry="18" fill="#7a4a24"/><circle cx="214" cy="134" r="13" fill="#7a4a24"/><ellipse cx="214" cy="138" rx="9" ry="8" fill="#e8c08a"/>'
  '<circle cx="202" cy="132" r="5" fill="#e8c08a" stroke="#7a4a24" stroke-width="2"/><circle cx="226" cy="132" r="5" fill="#e8c08a" stroke="#7a4a24" stroke-width="2"/>'
  '<circle cx="210" cy="135" r="1.8" fill="#2a1a0a"/><circle cx="218" cy="135" r="1.8" fill="#2a1a0a"/><path d="M210 141 q4 3 8 0" fill="none" stroke="#2a1a0a" stroke-width="1.2"/>'
  '<path d="M202 172 q-10 10 -6 20 M226 172 q10 10 6 20" fill="none" stroke="#7a4a24" stroke-width="5" stroke-linecap="round"/>'
  '<path d="M224 170 q24 10 14 30 q-8 10 -14 2" fill="none" stroke="#7a4a24" stroke-width="3"/>')
A('</g>')

# toucan on a branch (right)
A('<path d="M560 140 q-40 -6 -70 8" fill="none" stroke="#5a3a1a" stroke-width="6" stroke-linecap="round"/>')
A('<g class="ws-bob" style="animation-duration:2s"><ellipse cx="512" cy="126" rx="12" ry="18" fill="#1a1a1a"/><ellipse cx="514" cy="118" rx="8" ry="9" fill="#fff4c0"/>'
  '<path d="M520 110 q30 -2 34 10 q-20 4 -34 0 Z" fill="#ff9a1e" stroke="#c85a0a"/><path d="M548 114 q6 2 6 6 l-6 0 Z" fill="#1a1a1a"/>'
  '<circle cx="516" cy="112" r="3.2" fill="#56b7b0"/><circle cx="516" cy="112" r="1.4" fill="#1a1a1a"/><path d="M506 142 l-4 14 h10 Z" fill="#1a1a1a"/></g>')

# jaguar resting by the pool (front right)
JX = 470
A(f'<ellipse cx="{JX}" cy="244" rx="48" ry="15" fill="url(#jg-cat)" stroke="#8a5014" stroke-width="1.2"/><circle cx="{JX+46}" cy="234" r="15" fill="url(#jg-cat)" stroke="#8a5014" stroke-width="1.2"/>'
  f'<path d="M{JX+36} 222 l4 -8 l6 6 M{JX+50} 220 l6 -6 l2 8" fill="#c8801e" stroke="#8a5014"/>'
  f'<path d="M{JX+42} 234 q3 2 6 0 M{JX+50} 234 q3 2 6 0" fill="none" stroke="#2a1a0a" stroke-width="1.4"/><ellipse cx="{JX+54}" cy="240" rx="3" ry="2" fill="#2a1a0a"/>'
  f'<path d="M{JX+30} 254 h22 M{JX-10} 256 h22" stroke="#c8801e" stroke-width="6" stroke-linecap="round"/>')
A(f'<path class="ws-wave" style="transform-origin:{JX-46}px 242px" d="M{JX-46} 242 q-20 4 -22 -14" fill="none" stroke="#c8801e" stroke-width="6" stroke-linecap="round"/>')
for k in range(16):
    x, y = JX + random.uniform(-38, 34), 244 + random.uniform(-9, 8)
    A(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3" fill="none" stroke="#3a2210" stroke-width="1.6"/>')
s.shadow(JX + 10, 60, 262)

# foreground leaves
for (x, a, c) in ((40, -40, '#2e8a3a'), (78, -70, '#3aa046'), (612, -120, '#2e8a3a'), (648, -150, '#3aa046'), (250, -80, '#1f6a2a')):
    r = math.radians(a)
    ex, ey = x + 70 * math.cos(r), 270 + 70 * math.sin(r)
    A(f'<g class="ws-rock" style="transform-origin:{x}px 270px"><path d="M{x} 270 Q{(x+ex)/2-18:.0f} {(270+ey)/2-10:.0f} {ex:.0f} {ey:.0f} Q{(x+ex)/2+18:.0f} {(270+ey)/2+10:.0f} {x} 270 Z" fill="{c}" stroke="#0f3a14" stroke-width="1"/>'
      f'<path d="M{x} 270 L{ex:.0f} {ey:.0f}" stroke="#0f3a14" stroke-width="1" opacity=".6"/></g>')
s.footlights()
s.save('assets/themes/jungle/world.svg')
