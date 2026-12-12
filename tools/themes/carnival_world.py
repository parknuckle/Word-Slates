"""Draw the Carnival midway miniature (assets/themes/carnival/world.svg).

Layered illustration for the Level 1 Mystery Bonus reveal: Ferris wheel,
carousel, striped attraction tent, ticket booth, ring-toss game booth with
prizes, snack stand, balloons, bunting and strings of bulbs.
Animation hooks (styled by the reveal component):
  .ws-spin / .ws-upright   Ferris wheel and level-hanging gondolas
  .ws-slide                carousel horses circling (strip slides, loops)
  .ws-bob                  gentle up/down (carousel horses, balloons)
  .ws-bulb                 lights: off until the world settles, then switch
                           on left to right (--on) and twinkle (--tw)
  .ws-wave                 flags
The bottom ~60 px sit inside the chest, behind its front panel.
Run: python3 tools/themes/carnival_world.py
"""
import math, random
random.seed(11)
W, H = 680, 330
out = []
A = out.append

RED, RED_D, CREAM, CREAM_D = '#c8212b', '#8e1219', '#f7ecd2', '#d9c6a0'
GOLD, GOLD_D, GOLD_L = '#e7b43c', '#a8741c', '#ffe08a'
TEAL, TEAL_L, NAVY, PINK = '#1f7f86', '#56b7b0', '#25335e', '#f29bb8'

A(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="A miniature carnival midway: Ferris wheel, carousel, attraction tent, ticket booth, games booth, snack stand and strings of lights">')
A('''<defs>
  <radialGradient id="cg-ground" cx="50%" cy="30%" r="70%"><stop offset="0" stop-color="#e8c27a"/><stop offset=".55" stop-color="#b9873e"/><stop offset="1" stop-color="#6b4317"/></radialGradient>
  <linearGradient id="cg-round" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".45"/><stop offset=".22" stop-color="#000" stop-opacity=".08"/><stop offset=".5" stop-color="#fff" stop-opacity=".12"/><stop offset=".78" stop-color="#000" stop-opacity=".08"/><stop offset="1" stop-color="#000" stop-opacity=".5"/></linearGradient>
  <linearGradient id="cg-roof" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".38"/><stop offset=".45" stop-color="#fff" stop-opacity=".14"/><stop offset="1" stop-color="#000" stop-opacity=".42"/></linearGradient>
  <linearGradient id="cg-brass" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#ffe9a6"/><stop offset=".45" stop-color="#e2a83a"/><stop offset="1" stop-color="#8a5a14"/></linearGradient>
  <linearGradient id="cg-brassH" x1="0" x2="1"><stop offset="0" stop-color="#8a5a14"/><stop offset=".5" stop-color="#ffe29a"/><stop offset="1" stop-color="#8a5a14"/></linearGradient>
  <radialGradient id="cg-glow" cx="50%" cy="85%" r="75%"><stop offset="0" stop-color="#fff2b8"/><stop offset=".35" stop-color="#ffb43a"/><stop offset="1" stop-color="#5a1a08"/></radialGradient>
  <radialGradient id="cg-inner" cx="50%" cy="40%" r="70%"><stop offset="0" stop-color="#ffd98a"/><stop offset=".6" stop-color="#b8571a"/><stop offset="1" stop-color="#4a1806"/></radialGradient>
  <radialGradient id="cg-bulb" cx="40%" cy="35%" r="65%"><stop offset="0" stop-color="#fffdf0"/><stop offset=".45" stop-color="#ffe27a"/><stop offset="1" stop-color="#e08a12"/></radialGradient>
  <radialGradient id="cg-halo" r="50%"><stop offset="0" stop-color="#ffd76a" stop-opacity=".75"/><stop offset="1" stop-color="#ffb020" stop-opacity="0"/></radialGradient>
  <radialGradient id="cg-bRed" cx="35%" cy="30%" r="70%"><stop offset="0" stop-color="#ff8a80"/><stop offset=".5" stop-color="#d9262e"/><stop offset="1" stop-color="#7d0f14"/></radialGradient>
  <radialGradient id="cg-bGold" cx="35%" cy="30%" r="70%"><stop offset="0" stop-color="#fff0b0"/><stop offset=".5" stop-color="#f0b632"/><stop offset="1" stop-color="#8f5c0e"/></radialGradient>
  <radialGradient id="cg-bTeal" cx="35%" cy="30%" r="70%"><stop offset="0" stop-color="#9fe6e6"/><stop offset=".5" stop-color="#23898f"/><stop offset="1" stop-color="#0d3f44"/></radialGradient>
  <radialGradient id="cg-bPink" cx="35%" cy="30%" r="70%"><stop offset="0" stop-color="#ffd3e2"/><stop offset=".5" stop-color="#e5739b"/><stop offset="1" stop-color="#8a2e52"/></radialGradient>
  <linearGradient id="cg-horse" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#fffaf0"/><stop offset="1" stop-color="#d8c8a8"/></linearGradient>
  <filter id="cg-soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="3"/></filter>
</defs>''')

def bulb(x, y, r=3.2):
    on = 0.05 + (x / W) * 1.1            # switch on in a sweep from left to right
    tw = on + 1.2 + random.uniform(0, 2.4)  # then twinkle, each on its own beat
    A(f'<g class="ws-bulb" style="--on:{on:.2f}s;--tw:{tw:.2f}s"><circle cx="{x:.1f}" cy="{y:.1f}" r="{r*2.6:.1f}" fill="url(#cg-halo)"/>'
      f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="url(#cg-bulb)"/></g>')

def catenary(x0, y0, x1, y1, sag, n):
    return [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n + sag * 4 * (i / n) * (1 - i / n)) for i in range(n + 1)]

def strand(x0, y0, x1, y1, sag, n=36, every=3, r=2.8):
    pts = catenary(x0, y0, x1, y1, sag, n)
    A('<polyline fill="none" stroke="#3b2410" stroke-width="1.3" points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + '"/>')
    for x, y in pts[2:-1:every]:
        bulb(x, y + 2.5, r)

def bunting(x0, y0, x1, y1, sag, n=10):
    pts = catenary(x0, y0, x1, y1, sag, n)
    A('<polyline fill="none" stroke="#3b2410" stroke-width="1" points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + '"/>')
    for i, (x, y) in enumerate(pts[1:-1]):
        c = [RED, GOLD, TEAL, CREAM][i % 4]
        A(f'<path d="M{x-5:.1f} {y:.1f} L{x+5:.1f} {y:.1f} L{x:.1f} {y+10:.1f} Z" fill="{c}" stroke="#2a1608" stroke-width=".6"/>')

def awning(x0, x1, y, colors, scallop=True, h=9):
    n = max(1, round((x1 - x0) / 12)); w = (x1 - x0) / n
    for k in range(n):
        c = colors[k % len(colors)]
        x = x0 + k * w
        A(f'<path d="M{x:.1f} {y-h} L{x+w:.1f} {y-h} L{x+w:.1f} {y} L{x:.1f} {y} Z" fill="{c}"/>')
        if scallop:
            A(f'<path d="M{x:.1f} {y} q{w/2:.1f} 8 {w:.1f} 0" fill="{c}" stroke="{GOLD}" stroke-width="1"/>')

def sign(cx, y, w, text, size=10, fill=NAVY):
    A(f'<rect x="{cx-w/2:.1f}" y="{y}" width="{w}" height="{size+8}" rx="4" fill="{fill}" stroke="url(#cg-brassH)" stroke-width="2"/>')
    A(f'<text x="{cx}" y="{y+size+3}" text-anchor="middle" font-family="Georgia, serif" font-weight="700" font-size="{size}" fill="{GOLD_L}" letter-spacing="1">{text}</text>')

# ================= ground =================
A('<ellipse cx="340" cy="300" rx="336" ry="62" fill="#3a1f0a"/>')
A('<ellipse cx="340" cy="294" rx="330" ry="58" fill="url(#cg-ground)"/>')
A('<path d="M90 300 Q340 238 600 300" fill="none" stroke="#f1d9a4" stroke-width="16" opacity=".35"/>')  # midway path
for cx, rx in ((100, 64), (268, 104), (470, 92), (590, 56), (46, 30)):
    A(f'<ellipse cx="{cx}" cy="264" rx="{rx}" ry="9" fill="#000" opacity=".28" filter="url(#cg-soft)"/>')

# ================= back: strings of lights =================
strand(100, 56, 470, 52, 40)
strand(470, 52, 676, 120, 30, n=24)
strand(4, 118, 100, 56, 18, n=14)

# ================= back: striped attraction tent =================
TX, PEAK, EAVE, BASE = 470, 58, 132, 250
body = f'M{TX-84} {EAVE} L{TX+84} {EAVE} L{TX+90} {BASE} L{TX-90} {BASE} Z'
A(f'<clipPath id="cg-tentBody"><path d="{body}"/></clipPath><g clip-path="url(#cg-tentBody)">')
for k, x in enumerate(range(TX-96, TX+100, 16)):
    A(f'<rect x="{x}" y="{EAVE-4}" width="16" height="{BASE-EAVE+8}" fill="{RED if k % 2 == 0 else CREAM}"/>')
A(f'<rect x="{TX-96}" y="{EAVE-4}" width="192" height="{BASE-EAVE+8}" fill="url(#cg-round)"/></g>')
roof = f'M{TX-96} {EAVE+6} Q{TX-48} {EAVE-26} {TX} {PEAK} Q{TX+48} {EAVE-26} {TX+96} {EAVE+6} Z'
A(f'<clipPath id="cg-tentRoof"><path d="{roof}"/></clipPath><g clip-path="url(#cg-tentRoof)">')
N = 12
for k in range(N):
    x0 = TX - 100 + k * 200 / N; x1 = x0 + 200 / N
    A(f'<path d="M{TX} {PEAK} L{x0:.1f} {EAVE+10} L{x1:.1f} {EAVE+10} Z" fill="{RED if k % 2 == 0 else CREAM}"/>')
A(f'<rect x="{TX-100}" y="{PEAK-4}" width="200" height="{EAVE-PEAK+16}" fill="url(#cg-roof)"/></g>')
for k in range(11):
    x = TX - 92 + k * 184 / 11
    A(f'<path d="M{x:.1f} {EAVE+3} q{92/11:.1f} 14 {184/11:.1f} 0" fill="{RED if k % 2 == 0 else CREAM}" stroke="{GOLD}" stroke-width="1.6"/>')
A(f'<path d="M{TX-94} {EAVE+3} H{TX+94}" stroke="url(#cg-brassH)" stroke-width="3.5"/>')
for k in range(12):
    bulb(TX - 92 + k * 184 / 11, EAVE + 3, 2.9)
A(f'<line x1="{TX}" y1="{PEAK}" x2="{TX}" y2="{PEAK-24}" stroke="#4a2c0e" stroke-width="3"/>')
A(f'<path class="ws-wave" style="transform-origin:{TX}px {PEAK-21}px" d="M{TX} {PEAK-22} q12 -5 24 2 q-5 5 2 10 q-12 -5 -26 0 Z" fill="{TEAL}" stroke="#0d3f44" stroke-width="1"/>')
A(f'<circle cx="{TX}" cy="{PEAK}" r="4.5" fill="url(#cg-brass)"/>')
sign(TX, 150, 96, 'FUN HOUSE', 11)
bunting(TX, PEAK + 8, TX - 92, EAVE - 2, 14, 7)
bunting(TX, PEAK + 8, TX + 92, EAVE - 2, 14, 7)

# ================= back-left: Ferris wheel =================
CX, CY, R = 100, 138, 82
A(f'<path d="M{CX-46} 262 L{CX} {CY} L{CX+46} 262" fill="none" stroke="#5a3510" stroke-width="10" stroke-linejoin="round"/>')
A(f'<path d="M{CX-46} 262 L{CX} {CY} L{CX+46} 262" fill="none" stroke="url(#cg-brass)" stroke-width="6" stroke-linejoin="round"/>')
A(f'<path d="M{CX-30} 226 H{CX+30}" stroke="url(#cg-brassH)" stroke-width="4"/>')
A(f'<g class="ws-spin" style="--cx:{CX}px;--cy:{CY}px">')
A(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="#5a3510" stroke-width="8"/>')
A(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="url(#cg-brassH)" stroke-width="4.5"/>')
A(f'<circle cx="{CX}" cy="{CY}" r="{R-13}" fill="none" stroke="{TEAL}" stroke-width="3"/>')
for i in range(16):
    a = 2 * math.pi * i / 16
    A(f'<line x1="{CX}" y1="{CY}" x2="{CX + R*math.cos(a):.1f}" y2="{CY + R*math.sin(a):.1f}" stroke="#c99a3a" stroke-width="1.7"/>')
for i in range(16):
    a, b = 2*math.pi*i/16, 2*math.pi*(i+1)/16
    A(f'<line x1="{CX+R*math.cos(a):.1f}" y1="{CY+R*math.sin(a):.1f}" x2="{CX+(R-13)*math.cos(b):.1f}" y2="{CY+(R-13)*math.sin(b):.1f}" stroke="#9c6b22" stroke-width="1.1"/>')
for i in range(22):
    a = 2 * math.pi * i / 22
    bulb(CX + R*math.cos(a), CY + R*math.sin(a), 2.8)
GCOL = [RED, TEAL, GOLD, NAVY, RED, TEAL, GOLD, NAVY]
for i in range(8):
    a = 2 * math.pi * i / 8 + math.pi / 8
    px, py = CX + R*math.cos(a), CY + R*math.sin(a)
    A(f'<g class="ws-upright" style="transform-origin:{px:.1f}px {py:.1f}px">'
      f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{px:.1f}" y2="{py+7:.1f}" stroke="#3b2410" stroke-width="1.5"/>'
      f'<path d="M{px-12:.1f} {py+6:.1f} Q{px:.1f} {py-2:.1f} {px+12:.1f} {py+6:.1f} Z" fill="{GOLD}" stroke="#6b4512" stroke-width="1"/>'
      f'<path d="M{px-10:.1f} {py+8:.1f} H{px+10:.1f} L{px+8:.1f} {py+22:.1f} Q{px:.1f} {py+26:.1f} {px-8:.1f} {py+22:.1f} Z" fill="{GCOL[i]}" stroke="#2a1608" stroke-width="1.1"/>'
      f'<path d="M{px-10:.1f} {py+11:.1f} H{px+10:.1f}" stroke="{GOLD_L}" stroke-width="1.5"/></g>')
A(f'<circle cx="{CX}" cy="{CY}" r="10" fill="url(#cg-brass)" stroke="#5a3510" stroke-width="2"/><circle cx="{CX}" cy="{CY}" r="3.6" fill="{RED}"/>')
A('</g>')

# ================= front: carousel =================
KX, KTOP, KEAVE, KFLOOR = 268, 98, 150, 252
# platform
A(f'<ellipse cx="{KX}" cy="{KFLOOR+4}" rx="98" ry="14" fill="#5a3510"/>')
A(f'<ellipse cx="{KX}" cy="{KFLOOR}" rx="96" ry="12" fill="url(#cg-brassH)"/>')
A(f'<ellipse cx="{KX}" cy="{KFLOOR-2}" rx="90" ry="9" fill="#7a2a12"/>')
# inside of the carousel: warm back wall + centre column
A(f'<clipPath id="cg-kIn"><rect x="{KX-88}" y="{KEAVE+4}" width="176" height="{KFLOOR-KEAVE-6}"/></clipPath>')
A(f'<rect x="{KX-88}" y="{KEAVE+4}" width="176" height="{KFLOOR-KEAVE-6}" fill="url(#cg-inner)"/>')
A(f'<rect x="{KX-12}" y="{KEAVE+4}" width="24" height="{KFLOOR-KEAVE-6}" fill="url(#cg-brassH)"/>')
for k in range(5):
    A(f'<rect x="{KX-11}" y="{KEAVE+12+k*18}" width="22" height="9" rx="2" fill="{[RED, TEAL][k % 2]}" opacity=".9"/>')

def horse(x, base_y, color, d):
    """A carousel horse on its brass pole; bobs on its own beat."""
    A(f'<g class="ws-bob" style="animation-delay:-{d:.2f}s;animation-duration:1.6s">')
    A(f'<line x1="{x}" y1="{KEAVE+4}" x2="{x}" y2="{KFLOOR}" stroke="url(#cg-brassH)" stroke-width="3"/>')
    y = base_y
    # drawn facing right; mirrored about the pole so it faces the way the strip travels (left)
    A(f'<g transform="translate({2*x} 0) scale(-1 1)">')
    A(f'<path d="M{x-17} {y} q4 -12 20 -10 q10 0 14 -8 l5 -6 q4 -3 6 2 l-2 7 q-2 6 -8 9 q2 12 -6 16 '
      f'l2 14 h-4 l-3 -12 h-14 l-2 12 h-4 l0 -14 q-8 -4 -4 -10 Z" fill="url(#cg-horse)" stroke="#6b4a22" stroke-width="1.1"/>')
    A(f'<path d="M{x+16} {y-23} q-6 2 -6 10" fill="none" stroke="{GOLD}" stroke-width="2.4"/>')  # mane
    A(f'<path d="M{x-6} {y-9} h12 v6 h-12 Z" fill="{color}" stroke="{GOLD}" stroke-width="1"/>')  # saddle
    A(f'<path d="M{x-17} {y} q-6 -2 -8 6" fill="none" stroke="{GOLD}" stroke-width="2"/>')  # tail
    A('</g></g>')

# the horses circle: a strip of horses slides left and loops seamlessly
SP = 58  # spacing; strip period = 3 horses
A(f'<g clip-path="url(#cg-kIn)"><g class="ws-slide" style="--slide:-{3*SP}px">')
cols = [RED, TEAL, GOLD]
for k in range(7):
    x = KX - 116 + k * SP
    horse(x, 212 + (10 if k % 2 else 0), cols[k % 3], (k % 3) * 0.5)
A('</g></g>')
# canopy: striped cone + scalloped valance with bulbs + spinning finial flag
roof = f'M{KX-104} {KEAVE+4} Q{KX-56} {KEAVE-24} {KX} {KTOP} Q{KX+56} {KEAVE-24} {KX+104} {KEAVE+4} Z'
A(f'<clipPath id="cg-kRoof"><path d="{roof}"/></clipPath><g clip-path="url(#cg-kRoof)">')
for k in range(12):
    x0 = KX - 108 + k * 216 / 12; x1 = x0 + 216 / 12
    A(f'<path d="M{KX} {KTOP} L{x0:.1f} {KEAVE+8} L{x1:.1f} {KEAVE+8} Z" fill="{[RED, GOLD][k % 2]}"/>')
A(f'<rect x="{KX-108}" y="{KTOP-4}" width="216" height="{KEAVE-KTOP+14}" fill="url(#cg-roof)"/></g>')
A(f'<rect x="{KX-100}" y="{KEAVE}" width="200" height="12" fill="{TEAL}" stroke="url(#cg-brassH)" stroke-width="2"/>')
for k in range(10):
    x = KX - 100 + k * 20
    A(f'<path d="M{x} {KEAVE+12} q10 12 20 0" fill="{[RED, CREAM][k % 2]}" stroke="{GOLD}" stroke-width="1.2"/>')
for k in range(11):
    bulb(KX - 100 + k * 20, KEAVE + 6, 2.6)
A(f'<line x1="{KX}" y1="{KTOP}" x2="{KX}" y2="{KTOP-18}" stroke="#4a2c0e" stroke-width="2.6"/>')
A(f'<path class="ws-wave" style="transform-origin:{KX}px {KTOP-16}px" d="M{KX} {KTOP-17} l18 5 l-18 6 Z" fill="{RED}"/>')
A(f'<circle cx="{KX}" cy="{KTOP}" r="4" fill="url(#cg-brass)"/>')
sign(KX, KEAVE - 26, 92, 'CAROUSEL', 10, RED_D)

# ================= front-left: ticket booth =================
BX = 40
A(f'<rect x="{BX-22}" y="214" width="44" height="50" rx="3" fill="#7a2a12" stroke="#3b1608" stroke-width="1.4"/>')
A(f'<rect x="{BX-22}" y="214" width="44" height="50" fill="url(#cg-round)" opacity=".6"/>')
A(f'<rect x="{BX-14}" y="222" width="28" height="18" rx="2" fill="url(#cg-glow)" stroke="url(#cg-brassH)" stroke-width="1.6"/>')
awning(BX - 26, BX + 26, 214, [RED, CREAM])
A(f'<path d="M{BX-28} 205 L{BX} 190 L{BX+28} 205 Z" fill="{RED}" stroke="{GOLD}" stroke-width="1.4"/>')
sign(BX, 193, 48, 'TICKETS', 7)

# ================= front right of tent: ring-toss games booth with prizes =================
GX = 452
A(f'<rect x="{GX-46}" y="206" width="92" height="56" fill="#5a2a10" stroke="#2a1006" stroke-width="1.4"/>')
A(f'<rect x="{GX-40}" y="212" width="80" height="30" fill="url(#cg-inner)"/>')
for k in range(5):   # prizes: little bears hanging at the back
    x = GX - 32 + k * 16
    c = [PINK, GOLD, TEAL_L, PINK, GOLD][k]
    A(f'<circle cx="{x}" cy="222" r="5.2" fill="{c}" stroke="#6b3a1a" stroke-width=".8"/>'
      f'<circle cx="{x-4}" cy="217.5" r="2.2" fill="{c}"/><circle cx="{x+4}" cy="217.5" r="2.2" fill="{c}"/>'
      f'<ellipse cx="{x}" cy="231" rx="5" ry="6" fill="{c}" stroke="#6b3a1a" stroke-width=".8"/>')
A(f'<rect x="{GX-48}" y="242" width="96" height="7" fill="url(#cg-brassH)"/>')
for k in range(6):   # bottle pyramid
    bx = GX - 20 + (k if k < 3 else k - 2.5) * 13
    by = 242 if k < 3 else 232
    if k == 5: bx, by = GX - 0.5 * 13 + 6.5, 222
    A(f'<path d="M{bx-3:.1f} {by} v-7 q0 -3 2 -4 v-4 h2 v4 q2 1 2 4 v7 Z" fill="#2e7d4f" stroke="#123d24" stroke-width=".6"/>')
for k in range(3):
    A(f'<ellipse cx="{GX+26+k*6}" cy="{246-k*1.5}" rx="5" ry="2.2" fill="none" stroke="{[RED, GOLD, TEAL][k]}" stroke-width="1.6"/>')
awning(GX - 50, GX + 50, 206, [TEAL, CREAM])
sign(GX, 184, 64, 'GAMES', 10, RED_D)

# ================= front right: snack stand =================
SX = 592
A(f'<rect x="{SX-42}" y="208" width="84" height="56" rx="3" fill="#e9d6a6" stroke="#6b4a22" stroke-width="1.4"/>')
for k in range(7):
    A(f'<rect x="{SX-42+k*12}" y="236" width="6" height="28" fill="{RED}" opacity=".85"/>')
A(f'<rect x="{SX-42}" y="208" width="84" height="56" fill="url(#cg-round)" opacity=".5"/>')
A(f'<rect x="{SX-36}" y="214" width="72" height="20" fill="url(#cg-glow)"/>')
A(f'<rect x="{SX-44}" y="232" width="88" height="6" fill="url(#cg-brassH)"/>')
# popcorn box and cotton candy on the counter
A(f'<path d="M{SX-28} 232 l3 -16 h14 l3 16 Z" fill="{CREAM}" stroke="#8e1219" stroke-width="1"/>'
  f'<path d="M{SX-24} 216 v16 M{SX-19} 216 v16 M{SX-14} 216 v16" stroke="{RED}" stroke-width="2"/>')
for (x, y) in ((SX-25, 214), (SX-20, 211), (SX-15, 214), (SX-22, 209), (SX-17, 208)):
    A(f'<circle cx="{x}" cy="{y}" r="3.2" fill="#fff4c8" stroke="#e0b040" stroke-width=".6"/>')
for (x, c) in ((SX + 8, PINK), (SX + 22, TEAL_L)):
    A(f'<path d="M{x} 232 l-3 -12 h6 Z" fill="{CREAM}" stroke="#a08050" stroke-width=".6"/>'
      f'<ellipse cx="{x}" cy="214" rx="8" ry="7" fill="{c}"/><ellipse cx="{x-3}" cy="211" rx="3" ry="2.4" fill="#fff" opacity=".5"/>')
awning(SX - 46, SX + 46, 208, [GOLD, RED])
A(f'<path d="M{SX-48} 199 L{SX} 184 L{SX+48} 199 Z" fill="{GOLD}" stroke="{RED_D}" stroke-width="1.4"/>')
sign(SX, 176, 70, 'SNACKS', 10, RED_D)

# ================= balloons by the snack stand =================
for (bx, by, g, d) in ((646, 186, 'cg-bRed', 0), (662, 176, 'cg-bGold', .7), (656, 200, 'cg-bTeal', 1.2), (668, 196, 'cg-bPink', 1.8)):
    A(f'<g class="ws-bob" style="animation-delay:-{d}s"><path d="M{bx} {by+12} Q{bx-3} {by+40} 652 260" fill="none" stroke="#f3e4c0" stroke-width=".8" opacity=".8"/>'
      f'<ellipse cx="{bx}" cy="{by}" rx="9" ry="11.5" fill="url(#{g})"/><path d="M{bx-2} {by+11} l2 4 l2 -4 Z" fill="#7d0f14"/></g>')
A('<rect x="647" y="256" width="10" height="8" rx="2" fill="#5a3510"/>')

# ================= front footlights =================
for k in range(13):
    x = 70 + k * 45
    y = 280 + 10 * math.sin(math.pi * (k / 12))
    A(f'<rect x="{x-3}" y="{y-1:.1f}" width="6" height="10" fill="#4a2c0e"/>')
    bulb(x, y - 3, 3.0)

A('</svg>')
open('assets/themes/carnival/world.svg', 'w').write('\n'.join(out))
print('assets/themes/carnival/world.svg', sum(len(l) for l in out), 'bytes')
