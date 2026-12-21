"""Generate levels 27–36 with the same palette and stage as levels 17–26."""
import worlds_17_26 as art
from worlds_17_26 import (begin, finish, box, oval, path, group, end, clouds,
                          RED, RED_D, TEAL, TEAL_L, GOLD, GOLD_L, CREAM, NAVY,
                          ink, orange, leaf)


def apple(x, y):
    oval(x, y, 20, 19, RED)
    path(f'M{x} {y-15} q-4 -19 20 -15 q-2 14 -20 15', leaf)
    oval(x-8, y-7, 4, 6, CREAM)


def picnic():
    begin('picnic', leaf)
    clouds()
    for i in range(14):
        for j in range(3):
            box(88+i*36, 211+j*18, 37, 19, [CREAM, '#ed9992', RED][i%2+j%2], 0)
    path('M247 154 C247 -11 433 -11 433 154', 'none', art.brass, 17)
    for x in (268, 309, 352, 395):
        apple(x, 144)
    path('M207 153 H473 L450 238 H230Z', art.wood, GOLD, 4)
    for y in range(161, 236, 17):
        box(227, y, 226, 7, art.brass)
    for x in range(245, 450, 25):
        box(x, 151, 8, 84, art.brass)
    box(199, 146, 282, 16, art.brass)
    apple(170, 215)
    apple(510, 222)
    finish()


def sailing():
    begin('sailing')
    clouds()
    group('', 'ws-bob')
    box(332, 24, 9, 190, art.wood)
    path('M341 24 l70 11 -70 18Z', RED)
    path('M325 35 L165 184 H325Z', CREAM, GOLD)
    path('M351 63 Q454 96 497 182 H351Z', TEAL_L, CREAM)
    path('M179 169 L204 146 H325 V169Z', RED)
    path('M127 197 H542 L485 249 H186Z', NAVY, GOLD, 6)
    for x in range(202, 500, 45):
        art.s.bulb(x, 218, 6)
    end()
    for x in range(70, 600, 68):
        path(f'M{x} 245 q17 -14 34 0 t34 0', 'none', TEAL_L, 8)
    finish()


def school():
    begin('school', leaf)
    box(122, 128, 436, 128, RED_D)
    path('M88 132 L191 73 H489 L592 132Z', NAVY, GOLD)
    box(293, 56, 94, 71, CREAM)
    path('M268 57 L340 9 L412 57Z', RED, GOLD)
    oval(340, 83, 22, 22, NAVY)
    path('M340 68 V83 L353 90', 'none', CREAM, 4)
    for x in (144, 215, 413, 484):
        box(x, 152, 53, 66, CREAM)
        box(x+5, 157, 43, 56, TEAL)
        box(x+24, 157, 5, 56, CREAM)
        box(x, 182, 53, 5, CREAM)
    box(290, 159, 100, 97, art.wood)
    box(337, 161, 6, 95, GOLD)
    art.s.sign(340, 109, 177, 'SCHOOL', 23)
    for x in (319, 361):
        art.s.bulb(x, 208, 5)
    finish()


def autumn():
    begin('autumn', orange)
    for x, y, c in [(151, 157, GOLD), (516, 151, RED), (334, 96, orange)]:
        box(x-14, y, 28, 253-y, art.wood)
        for a, b in [(-45, 15), (44, 14), (0, -25), (0, 27)]:
            oval(x+a, y+b, 64, 54, c)
        path(f'M{x} 235 V{y-29} m0 90 l-59 -54 m59 73 l54 -59', 'none', art.wood, 10)
    for i in range(17):
        x = 85+i*31
        y = 62+(i*47)%164
        group(f'translate({x} {y}) rotate({i*41})', 'ws-bob')
        path('M0 16 Q-22 -7 0 -19 Q19 0 0 16Z', [GOLD_L, RED_D, GOLD][i%3])
        path('M0 19 V-6', 'none', ink, 2)
        end()
    finish()


def pizza():
    begin('pizza', RED_D)
    for r, color in [(126, art.wood), (119, orange), (104, RED), (97, GOLD_L)]:
        oval(340, 139, r, r, color)
    for angle in range(0, 360, 60):
        group(f'rotate({angle} 340 139)')
        path('M340 139 V24', 'none', RED_D, 3)
        oval(374, 79, 19, 19, RED)
        oval(373, 75, 12, 10, '#eb5343')
        oval(365, 111, 8, 10, leaf)
        end()
    for x in [162, 518]:
        box(x-12, 172, 24, 78, art.wood)
        box(x-19, 135, 38, 48, art.brass)
        for a in [-16, -3, 10]:
            box(x+a, 92, 7, 64, art.brass)
    art.s.strand(87, 43, 219, 48, 25)
    art.s.strand(461, 48, 593, 43, 25)
    finish()


def robots():
    begin('robots')
    for x, y, k, c in [(158, 118, .62, orange), (522, 118, .62, RED), (340, 36, .99, TEAL_L)]:
        group(f'translate({x} {y}) scale({k})')
        for i in [-1, 1]:
            box(i*33-14, 177, 28, 42, art.brass)
            box(i*33-24, 201, 48, 20, NAVY)
            box(i*88-13, 111, 26, 62, art.brass)
            oval(i*88, 171, 17, 17, c)
        box(-70, 93, 140, 96, c, 18)
        box(-49, 122, 98, 40, NAVY)
        for a in [-28, 0, 28]:
            art.s.bulb(a, 142, 8)
        group('', 'ws-bob')
        box(-4, -12, 8, 38, art.brass)
        oval(0, -11, 10, 10, RED)
        box(-83, 14, 166, 96, c, 24)
        box(-65, 29, 130, 51, NAVY, 19)
        for a in [-31, 31]:
            art.s.bulb(a, 54, 14)
        box(-28, 89, 56, 7, CREAM)
        end()
        end()
    finish()


def wedding():
    begin('wedding', leaf)
    path('M133 257 V140 C133 0 547 0 547 140 V257', 'none', art.brass, 19)
    art.s.strand(140, 113, 540, 113, 39)
    for i in range(3):
        w = 240-i*51
        y = 206-i*49
        box(340-w//2, y, w, 52, CREAM, 9)
        box(340-w//2, y+33, w, 10, '#fa95a9')
        for x in range(350-w//2, 340+w//2, 19):
            art.s.bulb(x, y+7, 3)
    for x in (318, 362):
        path(f'M{x} 43 a32 32 0 1 0 1 0', 'none', art.brass, 10)
    for x in [134, 546]:
        for y in range(135, 250, 34):
            oval(x, y, 18, 18, '#fa95a9')
            oval(x, y, 9, 9, RED)
    finish()


def mining():
    begin('mining', GOLD)
    path('M48 257 L143 121 L213 104 L297 25 L408 68 L478 63 L625 258Z', '#866253', ink, 6)
    path('M207 258 V101 H473 V258Z', ink, art.wood, 28)
    box(174, 85, 332, 31, art.wood)
    art.s.strand(211, 110, 465, 110, 36)
    for x in (144, 329, 514):
        for a in (-29, 29):
            oval(x+a, 239, 18, 18, NAVY)
            oval(x+a, 239, 8, 8, GOLD)
        for a in (-32, 0, 32):
            path(f'M{x+a} 207 l-20 -28 21 -27 20 28Z', GOLD_L if x == 329 else TEAL_L, GOLD)
        path(f'M{x-66} 184 h132 l-18 44 h-96Z', art.wood, art.brass, 4)
    finish()


def storm():
    begin('storm', NAVY)
    for x in range(131, 584, 39):
        for y in (152, 207):
            path(f'M{x} {y+x%21} l-17 28', 'none', TEAL_L, 6)
    group('', 'ws-bob')
    for x, y, r in [(181, 120, 52), (259, 91, 67), (354, 81, 69), (458, 105, 61), (517, 129, 43)]:
        oval(x, y, r+18, r, '#657493')
        oval(x, y+12, r+16, r-4, NAVY)
    end()
    path('M327 97 H405 L351 162 H393 L281 261 L318 188 H273Z', GOLD, CREAM, 5)
    for x in (195, 480):
        art.s.bulb(x, 131, 10)
    finish()


def baseball():
    begin('baseball', leaf)
    for x in [114, 566]:
        box(x-6, 87, 12, 172, NAVY)
        box(x-62, 48, 124, 62, NAVY)
        for a in range(-45, 46, 30):
            for y in (65, 92):
                art.s.bulb(x+a, y, 10)
    for k in (-1, 1):
        group(f'translate(340 150) scale({k} 1) rotate(58)')
        path('M-7 170 L-23 -150 Q0 -181 23 -150 L7 170Z', art.brass, ink)
        box(-14, 162, 28, 11, art.wood)
        end()
    group('', 'ws-bob')
    oval(340, 145, 95, 95, CREAM)
    for k in (-1, 1):
        group(f'translate(340 145) scale({k} 1)')
        path('M57 -74 Q-4 0 57 74', 'none', RED_D)
        for y in range(-60, 61, 15):
            path(f'M{18+y*y//180} {y-4} l17 8', 'none', RED, 4)
        end()
    end()
    finish()


if __name__ == '__main__':
    for draw in (picnic, sailing, school, autumn, pizza, robots, wedding, mining, storm, baseball):
        draw()
