"""Regenerate the ten miniature worlds with python tools/themes/worlds_17_26.py."""
from pathlib import Path
from scene import Scene, RED, CREAM, TEAL, GOLD, NAVY, GOLD_L, TEAL_L, RED_D

ROOT = Path(__file__).resolve().parents[2] / 'assets/themes'
ink, leaf, orange = '#382039', '#489257', '#f48238'


def begin(name, ground=TEAL):
    global s, brass, wood, shine
    s = Scene(name, name.title() + ' miniature')
    brass, wood, shine = map(s.u, ['brass', 'wood', 'round'])
    s.floor(GOLD_L, ground, ink)
    s.shadow(340, 245, 256)


def finish():
    folder = ROOT / s.p
    folder.mkdir(exist_ok=True)
    s.footlights()
    s.save(folder / 'world.svg')


def box(x, y, w, h, color, r=4):
    s.A(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{color}"/>')


def oval(x, y, a, b, color):
    s.A(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{color}"/>')


def path(d, color, stroke='none', width=3):
    s.A(f'<path d="{d}" fill="{color}" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>')


def group(transform='', motion=''):
    s.A(f'<g transform="{transform}"><g class="{motion}">')


def end():
    s.A('</g></g>')


def clouds():
    for x, y in [(145, 94), (507, 60)]:
        group(f'translate({x} {y})', 'ws-bob')
        for a, b, r in [(-27, 0, 18), (0, -10, 29), (28, 0, 16)]:
            oval(a, b, r, 15-b, CREAM)
        end()


def bakery():
    begin('bakery', GOLD)
    box(165, 88, 350, 168, CREAM)
    box(181, 143, 318, 99, wood)
    s.sign(340, 48, 235, 'BAKERY', 32)
    for i in range(12):
        x = 130 + i*35
        color = RED if i % 2 else GOLD_L
        path(f'M{160+i*30} 87 h30 L{x+35} 131 h-35Z', color)
        oval(x+17, 131, 18, 13, color)
    for x in [233, 340, 447]:
        group(f'translate({x} 193)')
        oval(0, 3, 48, 26, orange)
        oval(0, -3, 45, 22, GOLD)
        for a in [-21, 0, 21]:
            path(f'M{a} -19 l-10 20', 'none', CREAM, 6)
        end()
    box(142, 220, 396, 36, wood)
    box(136, 217, 408, 9, brass)
    for x in [117, 563]:
        for y in [235, 193]:
            path(f'M{x-28} {y} h56 l-7 28 h-42Z', TEAL)
            oval(x, y, 30, 14, '#ffb3bb')
            oval(x, y-14, 8, 8, RED)
    s.strand(152, 222, 528, 222, 23)
    finish()


def desert():
    begin('desert', orange)
    oval(390, 115, 89, 89, s.u('glow'))
    path('M42 257 Q166 74 371 182 T639 260Z', '#ca5835')
    path('M42 257 Q364 263 490 151 Q568 131 639 260Z', GOLD)
    oval(345, 239, 123, 18, TEAL)
    oval(343, 235, 105, 11, TEAL_L)
    for x, y, k in [(206, 242, 1), (491, 247, .67)]:
        group(f'translate({x} {y}) scale({k})')
        path('M-16 0 Q29 -77 0 -157 Q55 -84 15 0Z', wood)
        group('', 'ws-bob')
        for angle in [-120, -72, -29, 24, 75, 121]:
            group(f'rotate({angle} 0 -150)')
            path('M0 -150 Q26 -217 98 -191 Q47 -185 0 -150', leaf, '#225540')
            end()
        end()
        for a in [-10, 10]:
            oval(a, -142, 12, 13, wood)
        end()
    finish()


def music():
    begin('music', RED_D)
    for y in range(88, 169, 20):
        path(f'M65 {y} q135 -68 275 0 t275 0', 'none', brass, 4)
    for x, y, color in [(115, 137, RED), (225, 108, TEAL_L), (454, 194, GOLD), (551, 132, RED)]:
        group(f'translate({x} {y}) rotate(10)', 'ws-bob')
        oval(0, 0, 23, 16, color)
        box(15, -75, 8, 76, color)
        path('M15 -75 q48 0 35 42 q-7 -22 -35 -20Z', color)
        end()
    group('rotate(16 340 170)')
    path('M340 252 C240 252 259 189 291 169 C246 100 428 100 389 169 C422 189 440 252 340 252Z', orange, GOLD_L, 6)
    oval(340, 178, 26, 26, ink)
    box(323, 35, 34, 117, wood)
    box(316, 16, 48, 42, brass)
    box(308, 216, 64, 9, ink)
    for x in range(330, 351, 5):
        box(x, 30, 2, 190, CREAM)
    end()
    finish()


def airport():
    begin('airport')
    clouds()
    box(98, 159, 44, 97, CREAM)
    path('M84 166 L71 128 H169 L156 166Z', NAVY, brass, 5)
    box(81, 136, 78, 13, TEAL_L)
    box(117, 106, 6, 22, ink)
    s.bulb(120, 106, 5)
    group('rotate(-12 340 150)', 'ws-bob')
    path('M231 133 L160 46 H211 L336 133Z', TEAL)
    path('M170 125 L140 45 H182 L234 125 H482 Q544 126 566 169 Q532 199 229 180 L153 143Z', CREAM, NAVY)
    path('M482 132 L516 137 L539 154 H482Z', NAVY)
    for x in range(234, 469, 24):
        oval(x, 146, 7, 9, TEAL)
    path('M309 163 L198 220 H266 L409 163Z', RED, RED_D)
    end()
    box(188, 235, 378, 20, NAVY)
    for x in range(205, 550, 47):
        box(x, 242, 25, 5, CREAM)
    finish()


def fishing():
    begin('fishing')
    clouds()
    path('M50 253 Q350 206 630 253 L560 277 H120Z', TEAL_L)
    path('M112 246 Q160 -86 476 83 V124', 'none', wood, 7)
    path('M476 122 V215', 'none', CREAM)
    oval(476, 211, 13, 21, RED)
    group('translate(319 156) rotate(-18)', 'ws-bob')
    path('M-64 0 L-127 -49 Q-112 0 -127 49Z M-53 -31 L4 -77 L30 -32Z', orange, RED_D)
    oval(0, 0, 94, 51, TEAL)
    oval(8, 15, 83, 35, GOLD_L)
    for x in [-54, -29, -4]:
        path(f'M{x} -26 q-19 17 0 34', 'none', TEAL_L, 7)
    oval(50, -9, 17, 17, CREAM)
    oval(55, -9, 9, 10, ink)
    end()
    for x in [168, 292, 399, 560]:
        path(f'M{x} 238 q17 -14 34 0', 'none', CREAM, 6)
    finish()


def library():
    begin('library', GOLD)
    box(114, 62, 452, 196, wood)
    box(104, 53, 472, 14, brass)
    for y in (149, 239):
        for i in range(16):
            h = 50 + i*19 % 30
            x = 132 + i*26
            box(x, y-h, 25, h, [RED, TEAL, NAVY, leaf, orange][i % 5])
            box(x, y-h, 25, h, shine)
            for a in (9, 15):
                box(x, y-h+a, 25, 3, GOLD_L)
        box(107, y, 466, 9, brass)
    group('translate(340 239)', 'ws-bob')
    for side in (-1, 1):
        group(f'scale({side} 1)')
        path('M0 11 Q53 -10 134 0 L134 -111 Q41 -120 0 -88Z', CREAM, RED_D, 9)
        for y in range(-74, -8, 15):
            path(f'M18 {y} q45 -18 96 -13', 'none', '#97603f', 4)
        end()
    end()
    s.strand(114, 53, 566, 53, 27)
    finish()


def volcano():
    begin('volcano', RED_D)
    for x, y, r in [(359, 77, 27), (380, 55, 37), (426, 43, 34), (468, 45, 21)]:
        oval(x, y, r, r*.8, '#706076')
    path('M60 267 L184 154 L214 167 L290 94 H390 L467 178 L501 150 L630 269Z', '#673947')
    path('M60 267 L290 94 L181 260 L336 98 L285 265Z', '#a15542')
    path('M290 94 H390 L493 242 L397 157 L421 230 L357 142 L308 259 L321 150 L184 237Z', orange, RED)
    path('M297 99 H385 L440 178 L369 127 L371 147 L340 125 L319 171 L317 132 L265 164Z', GOLD_L)
    for x in range(292, 395, 16):
        s.flame(x, 100, 2 if x == 340 else 1.2, x/21)
    for x in range(189, 510, 27):
        s.bulb(x, 27+x*13 % 64, 5, orange)
    finish()


def cinema():
    begin('cinema', RED_D)
    box(110, 44, 460, 210, brass)
    box(121, 54, 438, 194, ink)
    box(155, 72, 370, 160, CREAM)
    for side in [-1, 1]:
        group(f'translate(340 0) scale({side} 1)')
        path('M205 65 H75 Q87 147 166 168 L110 239 H205Z', RED)
        path('M194 65 H122 Q135 154 180 162 L150 239 H194Z', RED_D)
        box(153, 160, 56, 11, brass)
        end()
    s.sign(340, 25, 252, 'CINEMA', 33)
    group('translate(340 146)')
    s.A('<g class="ws-spin" style="--cx:0px;--cy:0px">')
    oval(0, 0, 62, 62, NAVY)
    for angle in range(0, 360, 60):
        group(f'rotate({angle})')
        oval(0, 38, 13, 13, CREAM)
        end()
    oval(0, 0, 9, 9, brass)
    s.A('</g>')
    end()
    for x in range(129, 548, 54):
        box(x, 215, 49, 45, RED_D, 13)
        box(x, 215, 49, 28, RED, 12)
        s.bulb(x+24, 51)
    finish()


def bowling():
    begin('bowling', GOLD)
    path('M237 168 H443 L610 264 H70Z', wood, brass, 6)
    for x, y in [(155, 43), (525, 43), (245, 65), (435, 65), (340, 81)]:
        group(f'translate({x} {y})')
        pin = 'M-23 154 Q-45 112 -19 78 Q-6 59 -18 27 C-33 -11 33 -11 18 27 Q6 59 19 78 Q45 112 23 154Z'
        path(pin, CREAM, NAVY)
        for h in [38, 53]:
            box(-15, h, 30, 10, RED)
        path(pin, shine)
        end()
    oval(301, 202, 63, 63, '#6844aa')
    oval(301, 202, 63, 63, shine)
    for x, y in [(273, 176), (300, 165), (306, 195)]:
        oval(x, y, 9, 10, ink)
    for x in [121, 558]:
        s.bulb(x, 216, 6)
    finish()


def railway():
    begin('railway', leaf)
    clouds()
    box(53, 248, 574, 12, wood)
    box(70, 243, 540, 5, brass)
    for x in [81, 219]:
        box(x, 125, 134, 98, TEAL)
        box(x-6, 117, 146, 13, brass)
        for i in range(3):
            box(x+9+i*41, 138, 34, 44, GOLD_L)
    box(354, 92, 109, 137, RED)
    box(341, 83, 134, 15, wood)
    box(375, 109, 65, 55, NAVY)
    box(405, 109, 6, 55, brass)
    box(461, 146, 126, 79, NAVY)
    box(523, 97, 35, 54, ink)
    path('M522 116 L505 86 H575 L559 116Z', brass)
    box(570, 144, 18, 82, brass)
    s.bulb(590, 173, 12)
    box(79, 201, 528, 18, RED_D)
    for x in [108, 188, 248, 327, 401, 490, 554]:
        r = 39 if x == 401 else 25
        oval(x, 244-r, r, r, ink)
        oval(x, 244-r, r-6, r-6, brass)
        oval(x, 244-r, r-12, r-12, RED_D)
        oval(x, 244-r, 6, 6, GOLD_L)
    finish()


if __name__ == '__main__':
    for draw in (bakery, desert, music, airport, fishing, library, volcano, cinema, bowling, railway):
        draw()
