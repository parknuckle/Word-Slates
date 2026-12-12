"""Pirates miniature (assets/themes/pirates/world.svg): a pirate ship riding
rolling waves, Jolly Roger and lanterns on the rigging, a palm island with an
open treasure chest and a parrot, a rowboat and gulls.
Run: python3 tools/themes/pirates_world.py"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from scene import Scene, RED, RED_D, CREAM, GOLD, GOLD_L, TEAL, NAVY

s = Scene('pr', 'A miniature pirate cove: pirate ship on the waves, palm island with treasure chest and parrot', seed=21)
A, u = s.A, s.u
s.defs('''<linearGradient id="pr-sea" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#3fb6b0"/><stop offset=".5" stop-color="#17707a"/><stop offset="1" stop-color="#0b3a46"/></linearGradient>
<linearGradient id="pr-sail" x1="0" x2="1"><stop offset="0" stop-color="#d9c6a0"/><stop offset=".5" stop-color="#fbf3de"/><stop offset="1" stop-color="#cdb68a"/></linearGradient>
<linearGradient id="pr-hull" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#8a4a1c"/><stop offset="1" stop-color="#3e1c08"/></linearGradient>
<radialGradient id="pr-sand" cx="50%" cy="20%" r="80%"><stop offset="0" stop-color="#f6dc9a"/><stop offset="1" stop-color="#b98a40"/></radialGradient>
<radialGradient id="pr-gold" cx="40%" cy="30%" r="70%"><stop offset="0" stop-color="#fff6c0"/><stop offset=".5" stop-color="#f4c03a"/><stop offset="1" stop-color="#9a6410"/></radialGradient>''')

# ---- sea floor of the diorama ----
A('<ellipse cx="340" cy="300" rx="336" ry="62" fill="#062a33"/>')
A('<ellipse cx="340" cy="294" rx="330" ry="58" fill="url(#pr-sea)"/>')
A('<clipPath id="pr-seaClip"><ellipse cx="340" cy="294" rx="330" ry="58"/></clipPath>')

def waves(y, color, op, amp, period, dur_cls, slide):
    d = f'M-80 {y}'
    x = -80
    while x < 760 + period:
        d += f' q{period/4} {-amp} {period/2} 0 t{period/2} 0'
        x += period
    d += f' V340 H-80 Z'
    A(f'<g clip-path="url(#pr-seaClip)"><path class="ws-slide" style="--slide:-{period}px;animation-duration:{dur_cls}s" d="{d}" fill="{color}" opacity="{op}"/></g>')

waves(246, '#5fd0c4', .45, 5, 60, 4.5, 60)

# ---- island (right) with palm, treasure chest, parrot ----
A('<path d="M470 262 Q520 214 600 218 Q660 222 676 262 Z" fill="url(#pr-sand)"/>')
A('<path d="M470 262 Q520 214 600 218 Q660 222 676 262" fill="none" stroke="#fff3cc" stroke-width="2" opacity=".6"/>')
# palm trunk (segments) and fronds
segs = [(612, 226), (608, 205), (606, 184), (608, 164), (613, 146), (620, 130)]
for (x0, y0), (x1, y1) in zip(segs, segs[1:]):
    A(f'<path d="M{x0-6} {y0} L{x1-5} {y1} L{x1+5} {y1} L{x0+6} {y0} Z" fill="#8a5a26" stroke="#5a3510" stroke-width="1"/>')
for (dx, dy, c) in ((-58, 10, '#2f8a3a'), (-40, -22, '#3aa046'), (52, 6, '#2f8a3a'), (40, -24, '#3aa046'), (-8, -38, '#46b052'), (12, 24, '#26782f')):
    A(f'<path d="M620 130 q{dx*0.5:.0f} {dy-18:.0f} {dx} {dy} q{-dx*0.35:.0f} -6 {-dx} {-dy-2}" fill="{c}" stroke="#1d5a24" stroke-width="1"/>')
for x, y in ((614, 136), (626, 138), (620, 142)):
    A(f'<circle cx="{x}" cy="{y}" r="5" fill="#6b4a22" stroke="#3b2410" stroke-width="1"/>')
# parrot on a frond
A('<g class="ws-bob" style="animation-duration:1.8s">'
  '<path d="M584 138 q-8 2 -8 14 q0 12 8 18 q4 -14 2 -26 Z" fill="#1f9a4a"/>'
  '<ellipse cx="588" cy="148" rx="9" ry="12" fill="#d9262e"/><circle cx="590" cy="137" r="7" fill="#d9262e"/>'
  '<path d="M596 136 q6 1 5 6 q-3 -2 -6 -1 Z" fill="#f4c03a"/><circle cx="591" cy="135" r="1.6" fill="#111"/>'
  '<path d="M586 160 l-3 16 l4 0 l2 -14 Z" fill="#2a6fd0"/><path d="M590 160 l1 18 l4 -2 l-2 -16 Z" fill="#f4c03a"/></g>')
# treasure chest, lid open, gold glinting
A('<g>')
A('<path d="M520 222 l0 -16 q22 -12 44 0 l0 16 Z" fill="#7a3a14" stroke="#3b1608" stroke-width="1.4" transform="rotate(-18 520 222)"/>')
A('<rect x="518" y="222" width="48" height="28" rx="3" fill="url(#pr-hull)" stroke="#3b1608" stroke-width="1.4"/>')
A('<rect x="518" y="230" width="48" height="4" fill="url(#pr-brassH)"/><rect x="538" y="226" width="8" height="10" rx="1" fill="url(#pr-brass)"/>')
A('<ellipse cx="542" cy="222" rx="22" ry="7" fill="url(#pr-gold)"/>')
for (x, y) in ((530, 219), (542, 216), (553, 219), (536, 222), (548, 222)):
    A(f'<circle cx="{x}" cy="{y}" r="4.2" fill="url(#pr-gold)" stroke="#9a6410" stroke-width=".6"/>')
A('<path d="M548 214 l4 -10 l4 10 Z" fill="#c8212b" stroke="#7d0f14" stroke-width=".6"/>')
A('</g>')
for (x, y) in ((534, 212), (550, 208), (560, 217), (526, 216)):
    s.bulb(x, y, 2.0, 'url(#pr-gold)')
for (x, y) in ((500, 252), (648, 250), (662, 256), (486, 258)):
    A(f'<circle cx="{x}" cy="{y}" r="4" fill="url(#pr-gold)" stroke="#9a6410" stroke-width=".6"/>')

# ---- pirate ship (rocks on the waves) ----
SX = 250
A(f'<g class="ws-rock" style="transform-origin:{SX}px 250px">')
# masts and rigging
for mx, top in ((SX - 46, 52), (SX + 40, 70)):
    A(f'<rect x="{mx-3}" y="{top}" width="6" height="{214-top}" fill="#6b3a14" stroke="#3b1608" stroke-width="1"/>')
A(f'<path d="M{SX-150} 206 L{SX-46} 60 L{SX+40} 76 L{SX+128} 196" fill="none" stroke="#3b2410" stroke-width="1.2"/>')
for (x0, y0, x1, y1) in ((SX-46, 60, SX-120, 202), (SX-46, 60, SX+14, 200), (SX+40, 76, SX+100, 198), (SX+40, 76, SX-10, 200)):
    A(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="#3b2410" stroke-width=".9" opacity=".8"/>')
# sails (billowing)
for (mx, y0, w, h) in ((SX - 46, 72, 74, 56), (SX - 46, 134, 88, 56), (SX + 40, 90, 62, 50), (SX + 40, 146, 74, 48)):
    A(f'<path d="M{mx-w/2} {y0} Q{mx} {y0-8} {mx+w/2} {y0} Q{mx+w/2+8} {y0+h/2} {mx+w/2} {y0+h} Q{mx} {y0+h-10} {mx-w/2} {y0+h} Q{mx-w/2+8} {y0+h/2} {mx-w/2} {y0} Z" fill="url(#pr-sail)" stroke="#a89064" stroke-width="1"/>')
    A(f'<line x1="{mx-w/2-4}" y1="{y0}" x2="{mx+w/2+4}" y2="{y0}" stroke="#5a3510" stroke-width="3"/>')
# skull and crossbones on the main sail
A(f'<g transform="translate({SX-46} 162)"><path d="M-14 10 L14 -6 M-14 -6 L14 10" stroke="#2a1608" stroke-width="4" stroke-linecap="round"/>'
  '<circle cx="0" cy="-2" r="9" fill="#2a1608"/><rect x="-5" y="4" width="10" height="6" rx="2" fill="#2a1608"/>'
  '<circle cx="-3.5" cy="-3" r="2.4" fill="#f3e6c6"/><circle cx="3.5" cy="-3" r="2.4" fill="#f3e6c6"/></g>')
# crow's nest and Jolly Roger
A(f'<path d="M{SX-58} 92 h24 l-3 10 h-18 Z" fill="#7a3a14" stroke="#3b1608" stroke-width="1"/>')
A(f'<line x1="{SX-46}" y1="52" x2="{SX-46}" y2="30" stroke="#3b1608" stroke-width="2.4"/>')
A(f'<g class="ws-wave" style="transform-origin:{SX-46}px 33px"><path d="M{SX-46} 31 q14 -5 30 1 q-5 7 1 14 q-15 -5 -31 0 Z" fill="#111"/>'
  f'<circle cx="{SX-32}" cy="37" r="3.6" fill="#f3e6c6"/><path d="M{SX-38} 43 l12 -2 M{SX-38} 41 l12 2" stroke="#f3e6c6" stroke-width="1.4"/></g>')
# hull
hull = f'M{SX-150} 202 L{SX+132} 194 Q{SX+128} 236 {SX+96} 252 L{SX-118} 252 Q{SX-142} 236 {SX-150} 202 Z'
A(f'<path d="{hull}" fill="url(#pr-hull)" stroke="#2a1006" stroke-width="2"/>')
A(f'<path d="M{SX+132} 194 L{SX+150} 176 L{SX+142} 198 Z" fill="#6b3a14"/>')  # bowsprit
A(f'<path d="M{SX-150} 202 L{SX-158} 184 L{SX-112} 186 L{SX-108} 200 Z" fill="#7a3a14" stroke="#2a1006" stroke-width="1.4"/>')  # stern castle
A(f'<path d="M{SX-150} 210 L{SX+130} 202" stroke="url(#pr-brassH)" stroke-width="4"/>')
A(f'<path d="M{SX-136} 236 L{SX+112} 232" stroke="{RED_D}" stroke-width="6"/>')
for k in range(6):  # glowing portholes
    x = SX - 108 + k * 42
    A(f'<circle cx="{x}" cy="221" r="6.5" fill="url(#pr-brass)"/><circle cx="{x}" cy="221" r="4.2" fill="url(#pr-glow)"/>')
# lanterns along the rigging
for (x, y) in s.catenary(SX - 150, 200, SX - 46, 64, -14, 8)[1:-1] + s.catenary(SX + 40, 80, SX + 128, 194, -8, 6)[1:-1]:
    s.bulb(x, y, 2.5)
A('</g>')

# ---- rowboat and gulls ----
A('<g class="ws-rock" style="transform-origin:430px 250px;animation-duration:3s">'
  '<path d="M396 242 L462 242 Q456 256 440 258 L414 258 Q400 254 396 242 Z" fill="#8a4a1c" stroke="#3b1608" stroke-width="1.4"/>'
  '<path d="M398 246 L460 246" stroke="url(#pr-brassH)" stroke-width="2"/><line x1="420" y1="238" x2="448" y2="262" stroke="#5a3510" stroke-width="2.4"/></g>')
for (x, y, d) in ((380, 70, 0), (420, 52, .8), (520, 84, 1.4)):
    A(f'<path class="ws-bob" style="animation-delay:-{d}s;animation-duration:2.2s" d="M{x-12} {y} q6 -7 12 0 q6 -7 12 0" fill="none" stroke="#f7ecd2" stroke-width="2.4" stroke-linecap="round"/>')

# ---- front waves over the hulls ----
waves(258, '#2aa0a0', .9, 6, 70, 3.6, 70)
waves(268, '#167a82', 1, 5, 54, 3, 54)
A('<g clip-path="url(#pr-seaClip)"><path d="M0 262 H680" stroke="#bff3ea" stroke-width="2" stroke-dasharray="10 16" opacity=".5"/></g>')
s.footlights()
s.save('assets/themes/pirates/world.svg')
