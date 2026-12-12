"""Breakfast miniature (assets/themes/breakfast/world.svg): a sunny breakfast
table under a rising sun: stacked pancakes with butter and syrup, eggs and
bacon, a steaming coffee mug, a chrome toaster popping toast, juice, a spoon
and fork, a flower vase and cafe string lights.
Run: python3 tools/themes/breakfast_world.py"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from scene import Scene, RED, RED_D, CREAM, GOLD, GOLD_L, TEAL, NAVY

s = Scene('bf', 'A miniature breakfast table: rising sun, pancakes, eggs and bacon, steaming coffee, toaster popping toast, juice', seed=66)
A, u = s.A, s.u
s.defs('''<radialGradient id="bf-sun" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fffbe0"/><stop offset=".6" stop-color="#ffd25a"/><stop offset="1" stop-color="#f0962a"/></radialGradient>
<linearGradient id="bf-chrome" x1="0" x2="1"><stop offset="0" stop-color="#8a8f98"/><stop offset=".3" stop-color="#f4f6f8"/><stop offset=".55" stop-color="#b8bcc4"/><stop offset=".8" stop-color="#ffffff"/><stop offset="1" stop-color="#7a7f88"/></linearGradient>
<linearGradient id="bf-cake" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#f2c272"/><stop offset=".6" stop-color="#d0893a"/><stop offset="1" stop-color="#a8621e"/></linearGradient>
<linearGradient id="bf-plate" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#d8dce4"/></linearGradient>
<linearGradient id="bf-juice" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#ffc040"/><stop offset="1" stop-color="#f07a10"/></linearGradient>
<linearGradient id="bf-toast" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#e8a858"/><stop offset="1" stop-color="#b8702a"/></linearGradient>''')

# rising sun with slowly turning rays
A('<g class="ws-spin" style="--cx:340px;--cy:120px;animation-duration:40s">')
for k in range(16):
    a = 2 * math.pi * k / 16
    A(f'<path d="M340 120 L{340 + 120*math.cos(a-0.07):.1f} {120 + 120*math.sin(a-0.07):.1f} L{340 + 120*math.cos(a+0.07):.1f} {120 + 120*math.sin(a+0.07):.1f} Z" fill="#ffe08a" opacity=".35"/>')
A('</g>')
A('<circle cx="340" cy="120" r="62" fill="#fff3b0" opacity=".3"/><circle cx="340" cy="120" r="48" fill="url(#bf-sun)"/>')

# cafe string lights
s.strand(8, 40, 340, 52, 30, n=34)
s.strand(340, 52, 672, 40, 30, n=34)

# table top: warm wood with a checked runner
s.floor('#c98a4a', '#9a5a26', '#5a2e10', rim='#3a1a08')
A('<clipPath id="bf-run"><ellipse cx="340" cy="294" rx="330" ry="58"/></clipPath><g clip-path="url(#bf-run)">')
for r in range(4):
    for c in range(30):
        if (r + c) % 2 == 0:
            A(f'<rect x="{c*24-20}" y="{236 + r*12}" width="24" height="12" fill="#c8212b" opacity=".75"/>')
A('<rect x="-20" y="236" width="720" height="48" fill="#fff" opacity=".18"/></g>')

# juice glass (left back)
A('<path d="M70 196 L76 254 L104 254 L110 196 Z" fill="url(#bf-juice)" stroke="#fff" stroke-width="2" opacity=".95"/>')
A('<path d="M70 196 L110 196" stroke="#fff" stroke-width="3" opacity=".8"/><circle cx="104" cy="194" r="9" fill="#ffd040" stroke="#e08a10" stroke-width="1.4"/>')

# toaster with toast popping up
A('<g class="ws-bob" style="animation-duration:1.6s"><path d="M140 176 h40 v44 h-40 Z" fill="url(#bf-toast)" stroke="#8a4a14" stroke-width="1.2" rx="6"/><path d="M146 182 h28" stroke="#f8d49a" stroke-width="3"/>'
  '<path d="M186 170 h40 v50 h-40 Z" fill="url(#bf-toast)" stroke="#8a4a14" stroke-width="1.2"/><path d="M192 176 h28" stroke="#f8d49a" stroke-width="3"/></g>')
A('<rect x="128" y="196" width="112" height="60" rx="16" fill="url(#bf-chrome)" stroke="#5a5f68" stroke-width="1.5"/>')
A('<rect x="140" y="198" width="40" height="5" rx="2" fill="#2a2e36"/><rect x="188" y="198" width="40" height="5" rx="2" fill="#2a2e36"/>')
A('<rect x="236" y="216" width="10" height="16" rx="3" fill="#2a2e36"/><circle cx="160" cy="236" r="5" fill="#c8212b"/>')
s.shadow(184, 64, 262)

# pancake stack with butter and syrup (centre)
PX = 340
A(f'<ellipse cx="{PX}" cy="250" rx="72" ry="14" fill="url(#bf-plate)" stroke="#a8acb8" stroke-width="1.2"/>')
for k in range(5):
    y = 240 - k * 13
    A(f'<ellipse cx="{PX}" cy="{y}" rx="52" ry="11" fill="url(#bf-cake)" stroke="#8a4a14" stroke-width="1"/>')
A(f'<path d="M{PX-48} 186 Q{PX-30} 200 {PX-20} 188 Q{PX-10} 212 {PX+4} 190 Q{PX+16} 206 {PX+30} 188 Q{PX+40} 198 {PX+48} 186 Q{PX} 170 {PX-48} 186 Z" fill="#8a3a0a" opacity=".85"/>')
A(f'<rect x="{PX-12}" y="172" width="24" height="12" rx="2" fill="#fff1a0" stroke="#d8b840" stroke-width="1"/>')
A(f'<path d="M{PX+30} 192 q2 14 -2 22" fill="none" stroke="#8a3a0a" stroke-width="4" stroke-linecap="round" opacity=".85"/>')
for (x, y) in ((PX - 20, 176), (PX + 22, 172)):
    s.bulb(x, y, 1.8, '#fff6d0')

# eggs and bacon (right front plate)
EX = 476
A(f'<ellipse cx="{EX}" cy="252" rx="54" ry="12" fill="url(#bf-plate)" stroke="#a8acb8" stroke-width="1.2"/>')
A(f'<path d="M{EX-40} 246 q8 -12 20 -6 q10 -8 18 2" fill="none" stroke="#b8402a" stroke-width="6" stroke-linecap="round"/>'
  f'<path d="M{EX-40} 252 q8 -12 20 -6 q10 -8 18 2" fill="none" stroke="#d8705a" stroke-width="3" stroke-linecap="round"/>')
A(f'<path d="M{EX+2} 248 q-2 -14 14 -12 q16 -6 18 8 q4 10 -12 10 q-14 2 -20 -6 Z" fill="#fffaf0"/><circle cx="{EX+18}" cy="244" r="6" fill="#ffb420"/>')

# coffee mug with steam
MX = 586
A(f'<path d="M{MX-24} 200 L{MX-20} 252 L{MX+20} 252 L{MX+24} 200 Z" fill="#c8212b" stroke="#7d0f14" stroke-width="1.4"/>')
A(f'<path d="M{MX+22} 210 q18 2 14 18 q-4 12 -16 10" fill="none" stroke="#c8212b" stroke-width="6"/>')
A(f'<ellipse cx="{MX}" cy="200" rx="24" ry="6" fill="#4a2410" stroke="#7d0f14" stroke-width="1.4"/>')
A(f'<path d="M{MX-14} 222 h28" stroke="#fff" stroke-width="2" opacity=".5"/>')
for (dx, d) in ((-8, 0), (4, .7), (14, 1.3)):
    A(f'<path class="ws-wave" style="transform-origin:{MX+dx}px 196px;animation-delay:-{d}s;animation-duration:1.6s" d="M{MX+dx} 194 q-8 -10 0 -18 q8 -8 0 -18" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".55"/>')
s.shadow(MX, 30, 262)

# spoon and fork
A('<g transform="rotate(-8 270 258)"><ellipse cx="236" cy="258" rx="9" ry="5" fill="url(#bf-chrome)" stroke="#6a6f78" stroke-width="1"/><rect x="244" y="256" width="42" height="4" rx="2" fill="url(#bf-chrome)"/></g>')
A('<g transform="rotate(6 420 260)"><rect x="404" y="258" width="38" height="4" rx="2" fill="url(#bf-chrome)"/><path d="M442 254 h12 M442 258 h12 M442 262 h12" stroke="#b8bcc4" stroke-width="1.6"/></g>')

# flower vase (far right)
A('<path d="M640 216 q-10 20 0 40 h18 q10 -20 0 -40 Z" fill="#56b7b0" stroke="#1f7f86" stroke-width="1.2"/>')
for (x, y, c) in ((640, 190, RED), (656, 184, GOLD), (648, 200, PINK if False else '#f29bb8')):
    A(f'<line x1="649" y1="216" x2="{x}" y2="{y}" stroke="#3a7a2a" stroke-width="1.6"/>')
    A(f'<g class="ws-bob" style="animation-duration:2.4s"><circle cx="{x}" cy="{y}" r="6" fill="{c}"/><circle cx="{x}" cy="{y}" r="2.2" fill="#ffe08a"/></g>')
s.footlights()
s.save('assets/themes/breakfast/world.svg')
