"""Norman Rockwell Museum, Stockbridge, Massachusetts (Robert A. M. Stern, opened 1993, as the press and the museum give it).

Plan: read from an aerial photograph (Esri World Imagery), which shows every ridge and valley of the roofs; OpenStreetMap's
outline is simpler and lies 3.7 m further west, and the drawing is set to it, because the street map is. One photograph
of the front, from the north-west (Wikimedia Commons), shows the white clapboard front with its wide gable and recessed
porch, the open lantern over it, the larger roofs behind with a second lantern where they cross, and the gabled arm on
the west. The south and east sides were seen from the air only. No height is published: people at the door give 3.5 m
for the eaves, 7 m for the front gable, about 9.3 m for the main ridges and 11 and 12.6 m for the lanterns. The fall of
the ground, which bares a stone basement on the west, is left out. `along` runs north towards the front (bearing 342.6), `out` east.
"""
import math


def draw(h):
    lat, lon = 42.287917, -73.335864
    s = h.site(342.6, lat, lon - 3.7 / (111320 * math.cos(math.radians(lat))))
    part = h.part
    ridge = -5.8
    p = []
    # The front pavilion: rooms either side of a recessed porch, one gable over all.
    p.append(part(s.box(10, 21, -12.4, 1.1), 0, 3.5))
    for a, b in ((-12.4, -8.4), (-3.2, 1.1)):
        p.append(part(s.box(21, 24, a, b), 0, 3.5))
    for o in (-8.0, -3.6):
        p.append(part(s.circle(23.5, o, .3, 10), 0, 3.5))
    p.append(part(s.box(1, 24.4, -12.8, 1.4), 3.5, 7.0, 3.3, 'gabled'))
    # The main house behind it: a broad hipped roof, a small gable at its north end, and the cross roof with gables west and east.
    p.append(part(s.box(-28.2, 11.6, -18.0, 5.6), 0, 9.3, 5.8, 'hipped'))
    p.append(part(s.box(-9, 4.6, ridge - 4.2, ridge + 4.2), 6.8, 9.3, 2.2, 'gabled'))
    p.append(part(s.box(-26.2, -3.0, -18.6, 5.8), 0, 9.3, 5.8, 'gabled'))
    p.append([[s.box(-17.0, -10.6, -21.0, -18.4)], 0, 5.6, 1.7, 'gabled', None, 1])
    # The east arm and its small end pavilion.
    p.append(part(s.box(2.4, 12.4, -4.0, 16.6), 0, 6.3, 2.8, 'hipped'))
    p.append(part(s.box(1.6, 7.0, 16.0, 20.8), 0, 5.2, 1.9, 'gabled'))
    # The lanterns: a square base, four posts and a little pitched roof.
    for a, base, r in ((15.6, 6.0, 1.1), (-14.6, 8.4, 1.3)):
        top = round(base + (5.0 if r < 1.2 else 4.2), 1)
        p.append(part(s.box(a - r, a + r, ridge - r, ridge + r), base, round(top - 2.6, 1)))
        for x in (-1, 1):
            for y in (-1, 1):
                c, d = a + x * (r - .25), ridge + y * (r - .25)
                p.append(part(s.box(c - .2, c + .2, d - .2, d + .2), round(top - 2.6, 1), round(top - .8, 1)))
        p.append(part(s.box(a - r - .2, a + r + .2, ridge - r - .2, ridge + r + .2), round(top - .8, 1), top, .6, 'gabled'))
    outline = s.ring([(24, -12.4), (24, 1.1), (12.4, 1.1), (12.4, 16.6), (7.0, 16.6), (7.0, 20.8), (1.6, 20.8), (1.6, 16.6), (2.4, 5.6), (-28.2, 5.6), (-28.2, -18.0),
                      (-17.0, -18.4), (-17.0, -21.0), (-10.6, -21.0), (-10.6, -18.4), (11.6, -18.0), (11.6, -12.4)])
    # The front gable with the lantern on it and the porch below.
    mark = ['....###....',
            '....#.#....',
            '....###....',
            '...#####...',
            '.#########.',
            '###########',
            '###.....###',
            '###.#.#.###',
            '###.#.#.###']
    return {'o': [outline], 'p': p, 'v': 137, 'g': mark}
