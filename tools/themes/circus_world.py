"""Draw the Circus miniature world (assets/themes/circus/world.svg).

A layered illustration for the Mystery Bonus reveal. Animated parts carry
class names the reveal component styles:
  .ws-rock    the swinging trapeze
  .ws-upright counter-rotates so gondolas hang level
  .ws-bulb    twinkles (delay set per bulb)
  .ws-wave    flag flutter
The bottom ~60 px sit inside the chest, hidden behind its front panel.
Run: python3 tools/themes/circus_world.py
"""
import math, random
random.seed(7)
W, H = 680, 330
out = []
A = out.append

RED, RED_D, CREAM, CREAM_D = '#c8212b', '#8e1219', '#f7ecd2', '#d9c6a0'
GOLD, GOLD_D, GOLD_L = '#e7b43c', '#a8741c', '#ffe08a'
TEAL, NAVY = '#1f7f86', '#25335e'

A(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="A miniature circus: big top tent, a trapeze artist, a lion on a drum, ticket booth and lights">')
A('''<defs>
  <radialGradient id="ground" cx="50%" cy="30%" r="70%">
    <stop offset="0" stop-color="#e8c27a"/><stop offset=".55" stop-color="#b9873e"/><stop offset="1" stop-color="#6b4317"/>
  </radialGradient>
  <linearGradient id="roundShade" x1="0" x2="1">
    <stop offset="0" stop-color="#000" stop-opacity=".45"/><stop offset=".22" stop-color="#000" stop-opacity=".08"/>
    <stop offset=".5" stop-color="#fff" stop-opacity=".12"/><stop offset=".78" stop-color="#000" stop-opacity=".08"/>
    <stop offset="1" stop-color="#000" stop-opacity=".5"/>
  </linearGradient>
  <linearGradient id="roofShade" x1="0" x2="1">
    <stop offset="0" stop-color="#000" stop-opacity=".38"/><stop offset=".45" stop-color="#fff" stop-opacity=".14"/>
    <stop offset="1" stop-color="#000" stop-opacity=".42"/>
  </linearGradient>
  <linearGradient id="brass" x1="0" x2="0" y1="0" y2="1">
    <stop offset="0" stop-color="#ffe9a6"/><stop offset=".45" stop-color="#e2a83a"/><stop offset="1" stop-color="#8a5a14"/>
  </linearGradient>
  <linearGradient id="brassH" x1="0" x2="1">
    <stop offset="0" stop-color="#8a5a14"/><stop offset=".5" stop-color="#ffe29a"/><stop offset="1" stop-color="#8a5a14"/>
  </linearGradient>
  <radialGradient id="doorGlow" cx="50%" cy="85%" r="75%">
    <stop offset="0" stop-color="#fff2b8"/><stop offset=".35" stop-color="#ffb43a"/><stop offset="1" stop-color="#5a1a08"/>
  </radialGradient>
  <radialGradient id="bulb" cx="40%" cy="35%" r="65%">
    <stop offset="0" stop-color="#fffdf0"/><stop offset=".45" stop-color="#ffe27a"/><stop offset="1" stop-color="#e08a12"/>
  </radialGradient>
  <radialGradient id="bulbHalo" r="50%">
    <stop offset="0" stop-color="#ffd76a" stop-opacity=".75"/><stop offset="1" stop-color="#ffb020" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="balloonRed" cx="35%" cy="30%" r="70%"><stop offset="0" stop-color="#ff8a80"/><stop offset=".5" stop-color="#d9262e"/><stop offset="1" stop-color="#7d0f14"/></radialGradient>
  <radialGradient id="balloonGold" cx="35%" cy="30%" r="70%"><stop offset="0" stop-color="#fff0b0"/><stop offset=".5" stop-color="#f0b632"/><stop offset="1" stop-color="#8f5c0e"/></radialGradient>
  <radialGradient id="balloonTeal" cx="35%" cy="30%" r="70%"><stop offset="0" stop-color="#9fe6e6"/><stop offset=".5" stop-color="#23898f"/><stop offset="1" stop-color="#0d3f44"/></radialGradient>
  <filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="3"/></filter>
</defs>''')

def bulb(x, y, r=3.4, delay=None):
    d = random.uniform(0, 2.4) if delay is None else delay
    A(f'<g class="ws-bulb" style="animation-delay:-{d:.2f}s"><circle cx="{x:.1f}" cy="{y:.1f}" r="{r*2.6:.1f}" fill="url(#bulbHalo)"/>'
      f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="url(#bulb)"/></g>')

def catenary(x0, y0, x1, y1, sag, n):
    pts = []
    for i in range(n + 1):
        t = i / n
        x = x0 + (x1 - x0) * t
        y = y0 + (y1 - y0) * t + sag * 4 * t * (1 - t)
        pts.append((x, y))
    return pts

# ---------------- ground (the diorama floor) ----------------
A('<ellipse cx="340" cy="300" rx="336" ry="62" fill="#3a1f0a"/>')
A('<ellipse cx="340" cy="294" rx="330" ry="58" fill="url(#ground)"/>')
# sawdust ring path and footlights
A('<ellipse cx="350" cy="286" rx="150" ry="22" fill="#f1d9a4" opacity=".55"/>')
A('<ellipse cx="350" cy="286" rx="150" ry="22" fill="none" stroke="#fff4d6" stroke-width="2" stroke-dasharray="6 7" opacity=".6"/>')
# soft contact shadows
for cx, rx in ((120, 70), (360, 135), (540, 46), (615, 52)):
    A(f'<ellipse cx="{cx}" cy="266" rx="{rx}" ry="10" fill="#000" opacity=".28" filter="url(#soft)"/>')

# ---------------- string lights behind (back strand) ----------------
for (x0, y0, x1, y1, sag) in ((120, 60, 358, 38, 46), (362, 38, 612, 116, 40)):
    pts = catenary(x0, y0, x1, y1, sag, 40)
    A('<polyline fill="none" stroke="#3b2410" stroke-width="1.4" points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + '"/>')
    for x, y in pts[2:-1:3]:
        bulb(x, y + 2.5, 2.8)

# ---------------- trapeze rig with a swinging acrobat (left) ----------------
CX = 120
for x in (CX - 70, CX + 70):
    A(f'<path d="M{x} 268 L{x} 50" stroke="#5a3510" stroke-width="7"/><path d="M{x} 268 L{x} 50" stroke="url(#brass)" stroke-width="4"/>')
    bulb(x, 48, 3.2)
A(f'<path d="M{CX-72} 54 H{CX+72}" stroke="url(#brassH)" stroke-width="5"/>')
for i in range(7):
    bulb(CX - 60 + i * 20, 58, 2.6, delay=i * .3)
A(f'<g class="ws-rock" style="transform-origin:{CX}px 56px;animation-duration:1.8s">')
A(f'<path d="M{CX-18} 56 L{CX-18} 140 M{CX+18} 56 L{CX+18} 140" stroke="#efe6d2" stroke-width="1.6"/><path d="M{CX-20} 140 H{CX+20}" stroke="url(#brassH)" stroke-width="4" stroke-linecap="round"/>')
# acrobat hanging by the knees, arms down
A(f'<path d="M{CX-8} 140 q8 -10 16 0" fill="none" stroke="{TEAL}" stroke-width="6" stroke-linecap="round"/>'
  f'<path d="M{CX} 142 L{CX} 172" stroke="{RED}" stroke-width="10" stroke-linecap="round"/>'
  f'<path d="M{CX-3} 172 L{CX-10} 194 M{CX+3} 172 L{CX+10} 194" stroke="#f4c8a0" stroke-width="3.4" stroke-linecap="round"/>'
  f'<circle cx="{CX}" cy="180" r="8" fill="#f4c8a0"/><path d="M{CX-8} 184 q8 8 16 0" fill="#5a2a10"/>'
  f'<path d="M{CX-6} 150 h12 M{CX-6} 160 h12" stroke="{GOLD_L}" stroke-width="1.6"/>')
A('</g>')
# safety net
A(f'<path d="M{CX-66} 236 Q{CX} 250 {CX+66} 236" fill="none" stroke="#efe6d2" stroke-width="1.4"/>')
for k in range(1, 9):
    x = CX - 66 + k * 14.6
    A(f'<path d="M{x:.0f} 230 l-6 10 M{x:.0f} 230 l6 10" stroke="#efe6d2" stroke-width=".7" opacity=".7"/>')
# lion on a striped drum (front of the rig)
A(f'<path d="M{CX-30} 268 V236 H{CX+30} V268 Z" fill="{RED}" stroke="#5a0a10" stroke-width="1.2"/>'
  f'<path d="M{CX-30} 236 L{CX-10} 268 M{CX-10} 236 L{CX+10} 268 M{CX+10} 236 L{CX+30} 268" stroke="{GOLD_L}" stroke-width="4"/>'
  f'<ellipse cx="{CX}" cy="236" rx="30" ry="6" fill="{GOLD}" stroke="#6b4512"/>')
A(f'<g class="ws-bob" style="animation-duration:2s">'
  f'<ellipse cx="{CX+4}" cy="222" rx="22" ry="13" fill="#e8a83a" stroke="#8a5a14"/>'
  f'<circle cx="{CX-16}" cy="206" r="17" fill="#a85a14"/><circle cx="{CX-16}" cy="208" r="11" fill="#f0b84a"/>'
  f'<circle cx="{CX-20}" cy="205" r="1.6" fill="#2a1608"/><circle cx="{CX-12}" cy="205" r="1.6" fill="#2a1608"/><path d="M{CX-19} 212 q3 3 6 0" fill="none" stroke="#2a1608" stroke-width="1.2"/>'
  f'<path d="M{CX+24} 220 q16 -6 12 -20" fill="none" stroke="#e8a83a" stroke-width="3"/><circle cx="{CX+36}" cy="199" r="4" fill="#a85a14"/>'
  f'<path d="M{CX-10} 232 v6 M{CX+16} 232 v6" stroke="#e8a83a" stroke-width="5" stroke-linecap="round"/></g>')

# ---------------- small tent (right, behind the booth) ----------------
TX = 600
A('<g>')
body = f'M{TX-56} 168 L{TX+56} 168 L{TX+60} 262 Q{TX} 270 {TX-60} 262 Z'
A(f'<clipPath id="smallBody"><path d="{body}"/></clipPath>')
A(f'<g clip-path="url(#smallBody)">')
for k, x in enumerate(range(TX-64, TX+64, 14)):
    A(f'<rect x="{x}" y="160" width="14" height="120" fill="{GOLD if k % 2 else RED}"/>')
A(f'<rect x="{TX-64}" y="160" width="128" height="120" fill="url(#roundShade)"/></g>')
roof = f'M{TX-66} 172 L{TX} 112 L{TX+66} 172 Z'
A(f'<clipPath id="smallRoof"><path d="{roof}"/></clipPath><g clip-path="url(#smallRoof)">')
for k in range(9):
    x0 = TX - 66 + k * 132 / 9; x1 = x0 + 132 / 9
    if k % 2 == 0:
        A(f'<path d="M{TX} 112 L{x0:.1f} 174 L{x1:.1f} 174 Z" fill="{RED}"/>')
    else:
        A(f'<path d="M{TX} 112 L{x0:.1f} 174 L{x1:.1f} 174 Z" fill="{GOLD}"/>')
A(f'<rect x="{TX-66}" y="110" width="132" height="66" fill="url(#roofShade)"/></g>')
for k in range(8):
    x = TX - 60 + k * 120 / 7.5
    A(f'<path d="M{x:.1f} 172 q7.5 12 15 0" fill="{RED_D}" stroke="{GOLD}" stroke-width="1.4"/>')
A(f'<line x1="{TX}" y1="112" x2="{TX}" y2="94" stroke="#4a2c0e" stroke-width="2.4"/>')
A(f'<path class="ws-wave" style="transform-origin:{TX}px 96px" d="M{TX} 95 l20 5 l-20 6 Z" fill="{GOLD}"/>')
A(f'<path d="M{TX-16} 262 L{TX-16} 214 Q{TX} 200 {TX+16} 214 L{TX+16} 262 Z" fill="url(#doorGlow)"/>')
A('</g>')

# ---------------- big top (centre) ----------------
BX, TOP, EAVE, BASE = 360, 40, 150, 264
A('<g>')
body = f'M{BX-118} {EAVE} L{BX+118} {EAVE} L{BX+126} {BASE-4} Q{BX} {BASE+12} {BX-126} {BASE-4} Z'
A(f'<clipPath id="bigBody"><path d="{body}"/></clipPath><g clip-path="url(#bigBody)">')
for k, x in enumerate(range(BX-130, BX+132, 20)):
    A(f'<rect x="{x}" y="{EAVE-4}" width="20" height="{BASE-EAVE+20}" fill="{RED if k % 2 == 0 else CREAM}"/>')
A(f'<rect x="{BX-130}" y="{EAVE-4}" width="260" height="{BASE-EAVE+20}" fill="url(#roundShade)"/>')
A(f'<rect x="{BX-130}" y="{BASE-20}" width="260" height="30" fill="#000" opacity=".18"/></g>')
# gold hem along the bottom
A(f'<path d="M{BX-126} {BASE-4} Q{BX} {BASE+12} {BX+126} {BASE-4}" fill="none" stroke="url(#brassH)" stroke-width="4"/>')
# conical roof, striped, with radiating panels
roof = f'M{BX-134} {EAVE+6} Q{BX-70} {EAVE-40} {BX} {TOP} Q{BX+70} {EAVE-40} {BX+134} {EAVE+6} Z'
A(f'<clipPath id="bigRoof"><path d="{roof}"/></clipPath><g clip-path="url(#bigRoof)">')
N = 14
for k in range(N):
    x0 = BX - 140 + k * 280 / N; x1 = x0 + 280 / N
    A(f'<path d="M{BX} {TOP} L{x0:.1f} {EAVE+12} L{x1:.1f} {EAVE+12} Z" fill="{RED if k % 2 == 0 else CREAM}"/>')
A(f'<rect x="{BX-140}" y="{TOP-4}" width="280" height="{EAVE-TOP+20}" fill="url(#roofShade)"/></g>')
# scalloped valance with bulbs
n = 13
for k in range(n):
    x = BX - 130 + k * 260 / n
    A(f'<path d="M{x:.1f} {EAVE+2} q{130/n:.1f} 20 {260/n:.1f} 0" fill="{RED if k % 2 == 0 else CREAM}" stroke="{GOLD}" stroke-width="2"/>')
A(f'<path d="M{BX-132} {EAVE+3} H{BX+132}" stroke="url(#brassH)" stroke-width="4"/>')
for k in range(n + 1):
    bulb(BX - 130 + k * 260 / n, EAVE + 3, 3.2)
# entrance: warm glowing doorway with drawn-back flaps
A(f'<path d="M{BX-34} {BASE} L{BX-34} 206 Q{BX} 182 {BX+34} 206 L{BX+34} {BASE} Z" fill="url(#doorGlow)"/>')
A(f'<path d="M{BX-36} 204 Q{BX-30} 236 {BX-46} {BASE-2} L{BX-36} {BASE-2} Z" fill="{CREAM}" stroke="{CREAM_D}" stroke-width="1"/>')
A(f'<path d="M{BX+36} 204 Q{BX+30} 236 {BX+46} {BASE-2} L{BX+36} {BASE-2} Z" fill="{CREAM}" stroke="{CREAM_D}" stroke-width="1"/>')
A(f'<path d="M{BX-36} 204 Q{BX} 176 {BX+36} 204" fill="none" stroke="url(#brassH)" stroke-width="4"/>')
# sign over the door
A(f'<rect x="{BX-46}" y="172" width="92" height="22" rx="6" fill="{NAVY}" stroke="url(#brassH)" stroke-width="3"/>')
A(f'<text x="{BX}" y="188" text-anchor="middle" font-family="Georgia, serif" font-weight="700" font-size="14" fill="{GOLD_L}" letter-spacing="1.5">BIG TOP</text>')
# centre pole, topper and waving flag
A(f'<line x1="{BX}" y1="{TOP}" x2="{BX}" y2="{TOP-30}" stroke="#4a2c0e" stroke-width="3.4"/>')
A(f'<circle cx="{BX}" cy="{TOP-31}" r="4.5" fill="url(#brass)"/>')
A(f'<path class="ws-wave" style="transform-origin:{BX}px {TOP-26}px" d="M{BX} {TOP-27} q14 -6 28 2 q-6 6 2 12 q-14 -6 -30 0 Z" fill="{RED}" stroke="{RED_D}" stroke-width="1"/>')
A(f'<circle cx="{BX}" cy="{TOP}" r="5" fill="url(#brass)"/>')
# bunting from the peak down the roof
for side in (-1, 1):
    pts = catenary(BX, TOP + 8, BX + side * 128, EAVE - 4, 18, 8)
    A('<polyline fill="none" stroke="#3b2410" stroke-width="1" points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + '"/>')
    for i, (x, y) in enumerate(pts[1:-1]):
        c = [GOLD, TEAL, GOLD, RED][i % 4]
        A(f'<path d="M{x-5:.1f} {y:.1f} L{x+5:.1f} {y:.1f} L{x:.1f} {y+10:.1f} Z" fill="{c}" stroke="#2a1608" stroke-width=".6"/>')
A('</g>')

# ---------------- ticket booth (front right) ----------------
KX = 540
A('<g>')
A(f'<rect x="{KX-30}" y="206" width="60" height="58" rx="3" fill="#7a2a12" stroke="#3b1608" stroke-width="1.5"/>')
A(f'<rect x="{KX-30}" y="206" width="60" height="58" fill="url(#roundShade)" opacity=".7"/>')
A(f'<rect x="{KX-20}" y="216" width="40" height="22" rx="2" fill="url(#doorGlow)" stroke="url(#brassH)" stroke-width="2"/>')
A(f'<rect x="{KX-26}" y="242" width="52" height="5" fill="url(#brassH)"/>')
for k in range(6):  # striped awning
    x = KX - 36 + k * 12
    A(f'<path d="M{x} 206 L{x+12} 206 L{x+12} 198 L{x} 198 Z" fill="{RED if k % 2 == 0 else CREAM}"/>')
    A(f'<path d="M{x} 206 q6 8 12 0" fill="{RED if k % 2 == 0 else CREAM}" stroke="{GOLD}" stroke-width="1"/>')
A(f'<path d="M{KX-38} 198 L{KX} 182 L{KX+38} 198 Z" fill="{RED}" stroke="{GOLD}" stroke-width="1.5"/>')
A(f'<rect x="{KX-28}" y="186" width="56" height="13" rx="3" fill="{NAVY}" stroke="url(#brassH)" stroke-width="1.5"/>')
A(f'<text x="{KX}" y="196" text-anchor="middle" font-family="Georgia, serif" font-weight="700" font-size="9" fill="{GOLD_L}" letter-spacing="1">TICKETS</text>')
A('</g>')

# ---------------- balloons (front left of tent) ----------------
for (bx, by, g, d) in ((214, 196, 'balloonRed', 0), (232, 184, 'balloonGold', .6), (248, 200, 'balloonTeal', 1.1), (226, 210, 'balloonRed', 1.6)):
    A(f'<g class="ws-bob" style="animation-delay:-{d}s"><path d="M{bx} {by+13} Q{bx-4} {by+40} {234} 262" fill="none" stroke="#f3e4c0" stroke-width=".8" opacity=".8"/>'
      f'<ellipse cx="{bx}" cy="{by}" rx="10" ry="12.5" fill="url(#{g})"/><path d="M{bx-2} {by+12} l2 4 l2 -4 Z" fill="#7d0f14"/></g>')
A('<rect x="229" y="258" width="10" height="8" rx="2" fill="#5a3510"/>')

# ---------------- front footlights along the diorama edge ----------------
for k in range(13):
    x = 70 + k * 45
    y = 280 + 10 * math.sin(math.pi * (k / 12))
    A(f'<rect x="{x-3}" y="{y-1:.1f}" width="6" height="10" fill="#4a2c0e"/>')
    bulb(x, y - 3, 3.0)

A('</svg>')
open('assets/themes/circus/world.svg', 'w').write('\n'.join(out))
print('assets/themes/circus/world.svg', sum(len(l) for l in out), 'bytes')
