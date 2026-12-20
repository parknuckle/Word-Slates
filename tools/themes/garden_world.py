"""Garden miniature (assets/themes/garden/world.svg): rows of swaying tulips,
a tall sunflower, a watering can, a shovel and trowel in the soil, a
wheelbarrow, a birdhouse, fluttering butterflies and a picket fence.
Run: python3 tools/themes/garden_world.py"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from scene import Scene, RED, CREAM, GOLD, GOLD_L, TEAL, NAVY, PINK

s = Scene('gd', 'A miniature garden: tulips, a sunflower, watering can, shovel, wheelbarrow, birdhouse and butterflies', seed=48)
A, u = s.A, s.u
s.defs('''<linearGradient id="gd-can" x1="0" x2="1"><stop offset="0" stop-color="#1a5a60"/><stop offset=".4" stop-color="#56b7b0"/><stop offset="1" stop-color="#14484c"/></linearGradient>
<linearGradient id="gd-metal" x1="0" x2="1"><stop offset="0" stop-color="#7a808a"/><stop offset=".5" stop-color="#e8ecf2"/><stop offset="1" stop-color="#6a707a"/></linearGradient>''')

A('<ellipse cx="340" cy="150" rx="320" ry="140" fill="#8ad0e8" opacity=".25"/>')
# picket fence along the back
for x in range(30, 660, 26):
    A(f'<path d="M{x} 236 V160 l8 -10 l8 10 V236 Z" fill="#fbf6ec" stroke="#b8a888" stroke-width="1"/>')
A('<rect x="24" y="176" width="640" height="8" fill="#efe6d2"/><rect x="24" y="214" width="640" height="8" fill="#efe6d2"/>')
s.floor('#8cc860', '#5a9a3a', '#2e5a1c', rim='#3a2a10')
A('<ellipse cx="250" cy="252" rx="140" ry="14" fill="#6a3e1e"/><ellipse cx="250" cy="250" rx="130" ry="10" fill="#7a4a24"/>')

# tulip rows, swaying
cols = (RED, PINK, GOLD, '#c86ad8', RED, '#ff8a3a', PINK, GOLD)
for k in range(12):
    x = 130 + k * 21
    h = 54 + (k * 13) % 24
    c = cols[k % len(cols)]
    A(f'<g class="ws-rock" style="transform-origin:{x}px 252px;animation-duration:{2.6 + (k % 3) * .5:.1f}s;animation-delay:-{k*.3:.1f}s">'
      f'<path d="M{x} 252 V{252-h}" stroke="#2e7a2a" stroke-width="3"/><path d="M{x} {244-h/3:.0f} q-14 -4 -12 -22 q8 6 12 18" fill="#3a9a3a"/>'
      f'<path d="M{x-9} {252-h} q0 -16 9 -18 q9 2 9 18 q-4 4 -9 0 q-5 4 -9 0 Z" fill="{c}" stroke="#2a1608" stroke-width=".8"/></g>')

# sunflower (left)
A('<path d="M70 256 C66 200 74 150 72 104" stroke="#2e7a2a" stroke-width="6" fill="none"/><path d="M70 190 q-26 -6 -28 -24 q20 2 28 18 M72 160 q24 -6 28 -24 q-20 0 -28 18" fill="#3a9a3a"/>')
A('<g class="ws-spin" style="--cx:72px;--cy:100px;animation-duration:30s">')
for k in range(16):
    a = 2 * math.pi * k / 16
    A(f'<ellipse cx="{72+24*math.cos(a):.1f}" cy="{100+24*math.sin(a):.1f}" rx="12" ry="6" fill="#ffd040" stroke="#c8961e" stroke-width=".8" transform="rotate({math.degrees(a):.0f} {72+24*math.cos(a):.1f} {100+24*math.sin(a):.1f})"/>')
A('</g><circle cx="72" cy="100" r="16" fill="#6a3a14"/><circle cx="72" cy="100" r="11" fill="#4a2410"/>')

# shovel and trowel stuck in the soil
A('<g transform="rotate(10 412 250)"><rect x="408" y="132" width="8" height="100" fill="#b07a3e" stroke="#5a3a14"/><path d="M402 130 h20 v-12 h-20 Z" fill="#5a3a14"/>'
  '<path d="M398 230 h28 v20 q-14 18 -28 0 Z" fill="url(#gd-metal)" stroke="#4a4e58"/></g>')
A('<g transform="rotate(-14 446 252)"><rect x="442" y="206" width="8" height="26" rx="3" fill="#c8212b"/><path d="M440 232 h12 l-2 18 l-4 6 l-4 -6 Z" fill="url(#gd-metal)" stroke="#4a4e58"/></g>')

# watering can with drips
A('<path d="M488 214 h56 v40 h-56 Z" fill="url(#gd-can)" stroke="#0f3a3e" stroke-width="1.4"/><path d="M544 222 L590 196 L594 204 L548 234 Z" fill="url(#gd-can)" stroke="#0f3a3e"/>'
  '<ellipse cx="594" cy="198" rx="7" ry="9" fill="#56b7b0" stroke="#0f3a3e" transform="rotate(-30 594 198)"/>'
  '<path d="M496 214 q20 -30 40 0" fill="none" stroke="#1f7f86" stroke-width="5"/>')
for k, d in enumerate((0, .5, 1)):
    A(f'<circle class="ws-bob" style="animation-duration:.8s;animation-delay:-{d}s" cx="{598 + k*5}" cy="{214 + k*10}" r="2.4" fill="#8ad8ff"/>')
s.shadow(530, 50, 262)

# wheelbarrow (right front) and birdhouse on a post
A('<path d="M590 236 h70 l-12 22 h-48 Z" fill="#c8212b" stroke="#5a0a10"/><path d="M596 236 q10 -16 24 -6 q12 -12 26 2" fill="#6a3e1e"/>'
  '<circle cx="604" cy="262" r="8" fill="#2a2a2a"/><circle cx="604" cy="262" r="3" fill="#b8bcc4"/><path d="M650 250 l20 10" stroke="#5a3a14" stroke-width="3"/>')
A('<rect x="598" y="96" width="6" height="140" fill="#8a5a24"/><path d="M584 100 h34 v34 h-34 Z" fill="#e7b43c" stroke="#8a5a14"/><path d="M578 102 L601 80 L624 102 Z" fill="#c8212b" stroke="#5a0a10"/><circle cx="601" cy="116" r="5" fill="#3a1a08"/>')

# butterflies
for (x, y, c, d) in ((200, 120, '#f29bb8', 0), (330, 96, '#56b7b0', .7), (500, 140, '#ffb43a', 1.3)):
    A(f'<g class="ws-bob" style="animation-duration:1.6s;animation-delay:-{d}s"><g class="ws-wave" style="transform-origin:{x}px {y}px;animation-duration:.4s">'
      f'<path d="M{x} {y} q-14 -14 -16 0 q2 10 16 0 q14 -14 16 0 q-2 10 -16 0 Z" fill="{c}" stroke="#2a1608" stroke-width=".8"/></g>'
      f'<path d="M{x} {y-6} v12" stroke="#2a1608" stroke-width="1.6"/></g>')
s.footlights()
s.save('assets/themes/garden/world.svg')
