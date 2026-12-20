"""Castle miniature (assets/themes/castle/world.svg): a stone castle with
towers, cone roofs and waving pennants, a gate with a shield, torches, a
moat, a knight's tent and a small dragon flying overhead.
Run: python3 tools/themes/castle_world.py"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from scene import Scene, RED, RED_D, CREAM, GOLD, GOLD_L, TEAL, NAVY

s = Scene('cs', 'A miniature castle: stone towers with pennants, a gate with a shield, torches, a moat, a tent and a flying dragon', seed=19)
A, u = s.A, s.u
s.defs('''<linearGradient id="cs-stone" x1="0" x2="1"><stop offset="0" stop-color="#6a6e7a"/><stop offset=".45" stop-color="#c4c8d2"/><stop offset="1" stop-color="#5a5e6a"/></linearGradient>
<linearGradient id="cs-wall" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#b4b8c4"/><stop offset="1" stop-color="#7a7e8a"/></linearGradient>
<linearGradient id="cs-roof" x1="0" x2="1"><stop offset="0" stop-color="#1a2450"/><stop offset=".45" stop-color="#3a4a9a"/><stop offset="1" stop-color="#141c40"/></linearGradient>
<linearGradient id="cs-moat" x1="0" x2="1"><stop offset="0" stop-color="#1f6a86"/><stop offset=".5" stop-color="#5ac0d8"/><stop offset="1" stop-color="#1f6a86"/></linearGradient>''')

A('<ellipse cx="340" cy="150" rx="320" ry="140" fill="#3a4a8a" opacity=".3"/>')
s.floor('#7ab84a', '#4a8a2e', '#24501a', rim='#2a2010')
A('<ellipse cx="340" cy="252" rx="200" ry="16" fill="url(#cs-moat)"/><path d="M180 250 q40 -6 80 0 t80 0 t80 0 t80 0" fill="none" stroke="#e8fbff" stroke-width="1.6" opacity=".7"/>')

def battlements(x0, x1, y):
    for x in range(int(x0), int(x1) - 6, 14):
        A(f'<rect x="{x}" y="{y-10}" width="9" height="10" fill="url(#cs-wall)" stroke="#4a4e5a" stroke-width=".8"/>')

def tower(x, w, top, roof=True, flag_delay=0):
    A(f'<rect x="{x-w/2}" y="{top}" width="{w}" height="{246-top}" fill="url(#cs-stone)" stroke="#3a3e4a" stroke-width="1.4"/>')
    for y in range(int(top) + 14, 244, 14):
        off = 0 if (y // 14) % 2 == 0 else 7
        A(f'<path d="M{x-w/2} {y} h{w}" stroke="#5a5e6a" stroke-width=".7"/>')
    A(f'<rect x="{x-5}" y="{top+22}" width="10" height="16" rx="5" fill="#2a1a08"/>')
    if roof:
        A(f'<path d="M{x-w/2-6} {top} L{x} {top-50} L{x+w/2+6} {top} Z" fill="url(#cs-roof)" stroke="#0f1430" stroke-width="1.2"/>')
        A(f'<line x1="{x}" y1="{top-50}" x2="{x}" y2="{top-72}" stroke="#5a3a1a" stroke-width="2"/>')
        A(f'<path class="ws-wave" style="transform-origin:{x}px {top-72}px;animation-delay:-{flag_delay}s" d="M{x} {top-72} l24 6 l-24 6 Z" fill="{RED}"/>')
    else:
        battlements(x - w/2, x + w/2 + 6, top)

# castle wall and towers
A('<rect x="196" y="150" width="288" height="96" fill="url(#cs-wall)" stroke="#3a3e4a" stroke-width="1.4"/>')
for y in range(164, 246, 14):
    A(f'<path d="M196 {y} h288" stroke="#6a6e7a" stroke-width=".7"/>')
battlements(196, 488, 150)
tower(208, 44, 110, flag_delay=0)
tower(472, 44, 110, flag_delay=.6)
tower(340, 60, 90, flag_delay=1.1)
# gate with portcullis and shield
A('<path d="M310 246 V200 a30 30 0 0 1 60 0 V246 Z" fill="#2a1a08"/>')
for x in range(316, 368, 9):
    A(f'<line x1="{x}" y1="186" x2="{x}" y2="240" stroke="#6a6e7a" stroke-width="2"/>')
for y in range(196, 240, 10):
    A(f'<line x1="312" y1="{y}" x2="368" y2="{y}" stroke="#6a6e7a" stroke-width="2"/>')
A('<path d="M326 128 h28 v18 q0 16 -14 22 q-14 -6 -14 -22 Z" fill="#c8212b" stroke="url(#cs-brassH)" stroke-width="2.5"/><path d="M340 132 v32 M330 144 h20" stroke="#ffe08a" stroke-width="3"/>')
A('<path d="M318 246 L300 262 L380 262 L362 246 Z" fill="#8a5a24" stroke="#4a2a0a"/>')
# torches
for x in (290, 390):
    A(f'<rect x="{x-3}" y="208" width="6" height="18" fill="#5a3a1a"/>')
    s.flame(x, 210, .5, (x % 7) * .2)
s.shadow(340, 160, 262)

# knight's tent (left)
A('<path d="M70 252 L106 170 L142 252 Z" fill="#f7ecd2" stroke="#8a7a5a" stroke-width="1.2"/><path d="M88 252 L106 170 L124 252" fill="none" stroke="#c8212b" stroke-width="8"/>'
  '<path d="M98 252 L106 214 L114 252 Z" fill="#3a2a10"/><line x1="106" y1="170" x2="106" y2="150" stroke="#5a3a1a" stroke-width="2"/>'
  '<path class="ws-wave" style="transform-origin:106px 152px" d="M106 150 l18 5 l-18 5 Z" fill="#25335e"/>')
# a shield and spear at the tent
A('<path d="M140 224 h20 v12 q0 12 -10 16 q-10 -4 -10 -16 Z" fill="#25335e" stroke="url(#cs-brassH)" stroke-width="2"/><path d="M150 228 v20" stroke="#ffe08a" stroke-width="2"/>')
A('<line x1="168" y1="256" x2="176" y2="186" stroke="#8a5a24" stroke-width="2.4"/><path d="M174 186 l4 -12 l3 12 Z" fill="url(#cs-brassH)"/>')

# dragon flying (top right)
A('<g class="ws-bob" style="animation-duration:2.2s">')
A('<path d="M520 80 q30 -10 60 6 q20 10 40 -4 q-8 18 -36 18 q-26 0 -40 -8 Z" fill="#3a9a46" stroke="#14501e" stroke-width="1.4"/>')
A('<path d="M618 82 q14 -6 24 4 q-4 8 -16 6 Z" fill="#3a9a46" stroke="#14501e"/><circle cx="632" cy="84" r="1.8" fill="#ffe08a"/>')
A('<path d="M520 82 q-24 6 -36 -10 q12 4 20 0" fill="none" stroke="#3a9a46" stroke-width="5" stroke-linecap="round"/>')
A('<g class="ws-wave" style="transform-origin:566px 80px;animation-duration:.6s"><path d="M556 80 Q560 40 596 30 Q586 52 590 76 Z" fill="#56c060" stroke="#14501e" stroke-width="1.2"/></g>')
A('<path d="M640 88 q10 2 18 -4 q-4 8 -16 10" fill="#ffb43a" opacity=".8"/>')
A('</g>')
s.footlights()
s.save('assets/themes/castle/world.svg')
