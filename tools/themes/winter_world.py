"""Winter miniature (assets/themes/winter/world.svg): a snowman with a waving
scarf and top hat, a log cabin with icicles and a glowing window, snowy
pines, a frozen pond with skates, mittens on a line and falling snow.
Run: python3 tools/themes/winter_world.py"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from scene import Scene, RED, RED_D, CREAM, GOLD, GOLD_L, TEAL, NAVY

s = Scene('wt', 'A miniature winter scene: snowman, log cabin with icicles, snowy pines, a frozen pond with skates and falling snow', seed=12)
A, u = s.A, s.u
s.defs('''<linearGradient id="wt-pine" x1="0" x2="1"><stop offset="0" stop-color="#0f3a2a"/><stop offset=".5" stop-color="#2a6a4a"/><stop offset="1" stop-color="#0c2e20"/></linearGradient>
<linearGradient id="wt-log" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#9a5a26"/><stop offset="1" stop-color="#5a2e10"/></linearGradient>
<radialGradient id="wt-snow" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#c8d6e8"/></radialGradient>
<linearGradient id="wt-ice" x1="0" x2="1"><stop offset="0" stop-color="#bfe6f0"/><stop offset=".5" stop-color="#eefaff"/><stop offset="1" stop-color="#8ac8dc"/></linearGradient>''')

A('<ellipse cx="340" cy="150" rx="330" ry="150" fill="#2a3a6a" opacity=".35"/>')
for k in range(50):
    x, y, r = random.uniform(10, 670), random.uniform(8, 220), random.uniform(1.2, 3)
    A(f'<circle class="ws-bob" style="animation-duration:{random.uniform(1.6,3.4):.1f}s;animation-delay:-{random.uniform(0,3):.1f}s" cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#fff" opacity=".85"/>')
s.floor('#ffffff', '#dfe8f2', '#93a6bf', rim='#4a5a72')

# snowy pines
for (x, h) in ((66, 150), (580, 170), (626, 126), (250, 110)):
    for k in range(3):
        w, y0 = h * (0.42 - k * .1), 250 - k * h * .26
        A(f'<path d="M{x-w:.0f} {y0:.0f} L{x} {y0 - h*.42:.0f} L{x+w:.0f} {y0:.0f} Z" fill="url(#wt-pine)"/>'
          f'<path d="M{x-w*.7:.0f} {y0-h*.08:.0f} L{x} {y0 - h*.38:.0f} L{x+w*.5:.0f} {y0-h*.12:.0f}" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".9"/>')

# log cabin with icicles and a glowing window (left)
A('<rect x="90" y="164" width="140" height="92" fill="url(#wt-log)" stroke="#3a1a08" stroke-width="1.4"/>')
for y in range(172, 256, 12):
    A(f'<path d="M90 {y} h140" stroke="#4a2410" stroke-width="1.4"/>')
A('<path d="M76 168 L160 108 L244 168 Z" fill="#5a2e10" stroke="#3a1a08"/><path d="M72 170 L160 104 L248 170 L240 172 L160 114 L80 172 Z" fill="#fff"/>')
for x in range(84, 240, 12):
    l = 8 + (x * 7) % 14
    A(f'<path d="M{x} 171 l3 {l} l3 {-l}" fill="#dff4ff" stroke="#9ad0e6" stroke-width=".6"/>')
A('<rect x="106" y="190" width="34" height="30" fill="#ffd27a" stroke="#3a1a08" stroke-width="3"/><path d="M123 190 v30 M106 205 h34" stroke="#3a1a08" stroke-width="2"/>')
A('<rect class="ws-flicker" style="transform-origin:123px 205px" x="106" y="190" width="34" height="30" fill="#ffb43a" opacity=".45"/>')
A('<rect x="168" y="200" width="30" height="56" fill="#3a1a08"/><circle cx="192" cy="230" r="2" fill="#e7b43c"/>')
A('<rect x="196" y="112" width="16" height="34" fill="#7a3a1a"/><path d="M194 112 h20" stroke="#fff" stroke-width="5" stroke-linecap="round"/>')
for k, d in enumerate((0, .8, 1.6)):
    A(f'<circle class="ws-bob" style="animation-duration:2s;animation-delay:-{d}s" cx="{204 + k*6}" cy="{96 - k*16}" r="{5+k*2}" fill="#dfe8f2" opacity="{.7 - k*.18:.2f}"/>')
s.shadow(160, 90, 262)

# frozen pond with skates (front right)
A('<ellipse cx="500" cy="254" rx="92" ry="16" fill="url(#wt-ice)" stroke="#8ac8dc" stroke-width="2"/><path d="M440 252 q30 -8 60 2 q30 8 64 -2" fill="none" stroke="#fff" stroke-width="2" opacity=".8"/>')
for (x, c) in ((470, '#fff'), (512, RED)):
    A(f'<g class="ws-rock" style="transform-origin:{x}px 252px"><path d="M{x-10} 222 h14 v16 q12 0 14 8 h-28 Z" fill="{c}" stroke="#4a4e58" stroke-width="1.2"/>'
      f'<path d="M{x-12} 250 h34" stroke="#b8bcc4" stroke-width="2.4" stroke-linecap="round"/><path d="M{x-6} 228 h8 M{x-6} 233 h8" stroke="#4a4e58" stroke-width="1"/></g>')

# snowman (centre) with scarf and hat
X = 340
A(f'<circle cx="{X}" cy="230" r="30" fill="url(#wt-snow)"/><circle cx="{X}" cy="182" r="22" fill="url(#wt-snow)"/><circle cx="{X}" cy="146" r="16" fill="url(#wt-snow)"/>')
A(f'<rect x="{X-14}" y="104" width="28" height="28" fill="#1a1a1a"/><rect x="{X-22}" y="130" width="44" height="6" rx="2" fill="#1a1a1a"/><rect x="{X-14}" y="122" width="28" height="5" fill="#c8212b"/>')
A(f'<circle cx="{X-6}" cy="143" r="2.2" fill="#1a1a1a"/><circle cx="{X+6}" cy="143" r="2.2" fill="#1a1a1a"/><path d="M{X} 148 l16 4 l-16 3 Z" fill="#f08a20"/>')
for y in (176, 188, 222, 236):
    A(f'<circle cx="{X}" cy="{y}" r="2.6" fill="#1a1a1a"/>')
A(f'<path d="M{X-18} 162 q18 8 36 0 v8 q-18 8 -36 0 Z" fill="#c8212b"/>')
A(f'<path class="ws-wave" style="transform-origin:{X+12}px 168px" d="M{X+10} 166 l18 30 l-10 2 l-14 -28 Z" fill="#c8212b"/><path d="M{X+22} 190 l6 10 M{X+18} 192 l4 8" stroke="#fff" stroke-width="1.4"/>')
A(f'<path d="M{X-20} 180 l-30 -22 M{X-38} 167 l-6 -10 M{X+20} 180 l30 -18" stroke="#5a3a1a" stroke-width="3" stroke-linecap="round"/>')
s.shadow(X, 40, 262)

# mittens on a line
A('<path d="M560 110 Q610 128 664 112" fill="none" stroke="#5a3a1a" stroke-width="1.2"/>')
for (x, c) in ((588, '#1f7f86'), (614, RED), (640, GOLD)):
    A(f'<g class="ws-wave" style="transform-origin:{x}px 118px;animation-duration:1.8s"><path d="M{x-7} 118 h14 v14 q0 10 -7 10 q-7 0 -7 -10 Z" fill="{c}" stroke="#2a1608"/>'
      f'<path d="M{x+7} 126 q6 0 4 8" fill="none" stroke="{c}" stroke-width="4"/><rect x="{x-7}" y="118" width="14" height="4" fill="#fff"/></g>')
s.footlights()
s.save('assets/themes/winter/world.svg')
