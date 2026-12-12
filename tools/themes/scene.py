"""Shared drawing helpers for the Mystery Bonus miniature worlds.

Each theme script builds a 680 x 330 SVG. The bottom ~60 px sit inside the
chest (hidden behind its front panel), so the visible floor is ~y 236-270.

Animation hooks styled by the reveal component (styles/main.css):
  .ws-spin     rotate around --cx/--cy          .ws-upright  counter-rotate
  .ws-slide    slide by --slide and loop        .ws-bob      float up/down
  .ws-bulb     off until settled, then on (--on) and twinkling (--tw)
  .ws-wave     flutter                          .ws-flicker  firelight flicker
  .ws-rock     gentle rocking (set transform-origin inline)
"""
import math, random

W, H = 680, 330
RED, RED_D, CREAM, CREAM_D = '#c8212b', '#8e1219', '#f7ecd2', '#d9c6a0'
GOLD, GOLD_D, GOLD_L = '#e7b43c', '#a8741c', '#ffe08a'
TEAL, TEAL_L, NAVY, PINK = '#1f7f86', '#56b7b0', '#25335e', '#f29bb8'


class Scene:
    def __init__(self, prefix, label, seed=1):
        random.seed(seed)
        self.p = prefix
        self.out = []
        self.A = self.out.append
        p = prefix
        self.A(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{label}">')
        self.A(f'''<defs>
  <linearGradient id="{p}-round" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".45"/><stop offset=".22" stop-color="#000" stop-opacity=".08"/><stop offset=".5" stop-color="#fff" stop-opacity=".12"/><stop offset=".78" stop-color="#000" stop-opacity=".08"/><stop offset="1" stop-color="#000" stop-opacity=".5"/></linearGradient>
  <linearGradient id="{p}-roof" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".38"/><stop offset=".45" stop-color="#fff" stop-opacity=".14"/><stop offset="1" stop-color="#000" stop-opacity=".42"/></linearGradient>
  <linearGradient id="{p}-brass" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#ffe9a6"/><stop offset=".45" stop-color="#e2a83a"/><stop offset="1" stop-color="#8a5a14"/></linearGradient>
  <linearGradient id="{p}-brassH" x1="0" x2="1"><stop offset="0" stop-color="#8a5a14"/><stop offset=".5" stop-color="#ffe29a"/><stop offset="1" stop-color="#8a5a14"/></linearGradient>
  <radialGradient id="{p}-glow" cx="50%" cy="85%" r="75%"><stop offset="0" stop-color="#fff2b8"/><stop offset=".35" stop-color="#ffb43a"/><stop offset="1" stop-color="#5a1a08"/></radialGradient>
  <radialGradient id="{p}-bulb" cx="40%" cy="35%" r="65%"><stop offset="0" stop-color="#fffdf0"/><stop offset=".45" stop-color="#ffe27a"/><stop offset="1" stop-color="#e08a12"/></radialGradient>
  <radialGradient id="{p}-halo" r="50%"><stop offset="0" stop-color="#ffd76a" stop-opacity=".75"/><stop offset="1" stop-color="#ffb020" stop-opacity="0"/></radialGradient>
  <radialGradient id="{p}-fire" cx="50%" cy="80%" r="70%"><stop offset="0" stop-color="#fff6c0"/><stop offset=".4" stop-color="#ffb52e"/><stop offset=".8" stop-color="#e2461a"/><stop offset="1" stop-color="#a0200c" stop-opacity="0"/></radialGradient>
  <linearGradient id="{p}-wood" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#9a5a26"/><stop offset="1" stop-color="#5a2e10"/></linearGradient>
  <filter id="{p}-soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="3"/></filter>
  <filter id="{p}-blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>
</defs>''')

    # ---- references to the shared gradients ----
    def u(self, name):
        return f'url(#{self.p}-{name})'

    def defs(self, text):
        self.A(f'<defs>{text}</defs>')

    # ---- lights ----
    def bulb(self, x, y, r=3.2, color=None):
        on = 0.05 + (x / W) * 1.1
        tw = on + 1.2 + random.uniform(0, 2.4)
        fill = self.u('bulb') if color is None else color
        self.A(f'<g class="ws-bulb" style="--on:{on:.2f}s;--tw:{tw:.2f}s"><circle cx="{x:.1f}" cy="{y:.1f}" r="{r*2.6:.1f}" fill="{self.u("halo")}"/>'
               f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}"/></g>')

    @staticmethod
    def catenary(x0, y0, x1, y1, sag, n):
        return [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n + sag * 4 * (i / n) * (1 - i / n)) for i in range(n + 1)]

    def strand(self, x0, y0, x1, y1, sag, n=36, every=3, r=2.8, color=None):
        pts = self.catenary(x0, y0, x1, y1, sag, n)
        self.A('<polyline fill="none" stroke="#3b2410" stroke-width="1.3" points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + '"/>')
        for x, y in pts[2:-1:every]:
            self.bulb(x, y + 2.5, r, color)

    def bunting(self, x0, y0, x1, y1, sag, n=10, colors=(RED, GOLD, TEAL, CREAM)):
        pts = self.catenary(x0, y0, x1, y1, sag, n)
        self.A('<polyline fill="none" stroke="#3b2410" stroke-width="1" points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + '"/>')
        for i, (x, y) in enumerate(pts[1:-1]):
            c = colors[i % len(colors)]
            self.A(f'<path d="M{x-5:.1f} {y:.1f} L{x+5:.1f} {y:.1f} L{x:.1f} {y+10:.1f} Z" fill="{c}" stroke="#2a1608" stroke-width=".6"/>')

    def sign(self, cx, y, w, text, size=10, fill=NAVY, ink=GOLD_L):
        self.A(f'<rect x="{cx-w/2:.1f}" y="{y}" width="{w}" height="{size+8}" rx="4" fill="{fill}" stroke="{self.u("brassH")}" stroke-width="2"/>')
        self.A(f'<text x="{cx}" y="{y+size+3}" text-anchor="middle" font-family="Georgia, serif" font-weight="700" font-size="{size}" fill="{ink}" letter-spacing="1">{text}</text>')

    def shadow(self, cx, rx, y=264, op=.28):
        self.A(f'<ellipse cx="{cx}" cy="{y}" rx="{rx}" ry="9" fill="#000" opacity="{op}" filter="{self.u("soft")}"/>')

    def floor(self, fill_top, fill_mid, fill_edge, rim='#3a1f0a'):
        """The round diorama floor (the part above y ~236 shows)."""
        self.defs(f'<radialGradient id="{self.p}-ground" cx="50%" cy="30%" r="70%"><stop offset="0" stop-color="{fill_top}"/><stop offset=".55" stop-color="{fill_mid}"/><stop offset="1" stop-color="{fill_edge}"/></radialGradient>')
        self.A(f'<ellipse cx="340" cy="300" rx="336" ry="62" fill="{rim}"/>')
        self.A(f'<ellipse cx="340" cy="294" rx="330" ry="58" fill="{self.u("ground")}"/>')

    def footlights(self):
        for k in range(13):
            x = 70 + k * 45
            y = 280 + 10 * math.sin(math.pi * (k / 12))
            self.A(f'<rect x="{x-3}" y="{y-1:.1f}" width="6" height="10" fill="#4a2c0e"/>')
            self.bulb(x, y - 3, 3.0)

    def flame(self, x, y, s=1.0, delay=0.0):
        """A flickering flame whose base sits at (x, y)."""
        self.A(f'<g class="ws-flicker" style="transform-origin:{x:.1f}px {y:.1f}px;animation-delay:-{delay:.2f}s">'
               f'<ellipse cx="{x}" cy="{y-10*s:.1f}" rx="{22*s:.1f}" ry="{20*s:.1f}" fill="#ffb43a" opacity=".35" filter="{self.u("blur")}"/>'
               f'<path d="M{x-11*s:.1f} {y} q-3 {-14*s:.1f} {6*s:.1f} {-24*s:.1f} q0 {8*s:.1f} {5*s:.1f} {10*s:.1f} q{3*s:.1f} {-10*s:.1f} {8*s:.1f} {-16*s:.1f} q{6*s:.1f} {14*s:.1f} {3*s:.1f} {30*s:.1f} Z" fill="{self.u("fire")}"/>'
               f'<path d="M{x-5*s:.1f} {y} q0 {-8*s:.1f} {5*s:.1f} {-14*s:.1f} q{5*s:.1f} {8*s:.1f} {3*s:.1f} {14*s:.1f} Z" fill="#fff4b0"/></g>')

    def save(self, path):
        self.A('</svg>')
        open(path, 'w').write('\n'.join(self.out))
        print(path, sum(len(l) for l in self.out), 'bytes')
