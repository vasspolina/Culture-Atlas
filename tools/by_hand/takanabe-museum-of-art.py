"""Takanabe Museum of Art, in the moated ground of the old castle: two white halls under tiled gable roofs, lower tiled roofs
running round them to an entrance court on the north-west, and a flat-roofed link with a small open court between them.

Plan: the roofs as the aerial pictures of Japan's mapping agency and of Esri show them, which lean opposite ways, taken half
way between; OpenStreetMap's outline lies 2 to 3 m north of both. No open height survey covers the town. Heights are solved
from two drone pictures (takanabe-kankou.com, miyazaki.keizai.biz) and one from the road (miyazaki.keizai.biz) together
against the plan, good to about .4 m: north hall ridge 8.8 m and eaves 5.4 m; south hall 8.9 and 5 m, its lower east part
7.5 and 5.5 m (good to .6 m); eaves of the low roofs 2.45 m. Read from single photographs: the flat link 3.3 m and the lower
roof at the west end of the south hall, 6 m. Estimated: the south slopes, which only the aerial pictures show.
`along` runs east by south (100 degrees), `out` runs south by west.
"""


def draw(h):
    s = h.site(100, 32.12083333, 131.50388889)
    LOW = 2.35
    p = []
    def box(a0, a1, o0, o1, low, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), low, top, roof, shape))
    def lean(edge, line, low, high, base):
        q = s.slope(edge, line, low, high)
        q[1] = base
        p.append(q)
    # The north hall.
    box(-8.9, 15.5, -24.5, -8.7, 0, 5.4)
    box(-9.4, 15.7, -24.9, -8.3, 5.4, 8.8, 3.4, 'gabled')
    # The south hall, and its lower east part.
    box(-27.1, -7.7, .3, 17.7, 0, 5)
    box(-27.5, -7.5, -.2, 18.2, 5, 8.9, 3.9, 'gabled')
    box(-7.7, 14.7, 3.5, 17.7, 0, 4.4)
    lean([(-7.5, 3.3), (14.9, 3.3)], [(-7.5, 9), (14.9, 9)], 5.5, 7.45, 4.4)
    lean([(-7.5, 18.2), (14.9, 18.2)], [(-7.5, 9), (14.9, 9)], 4.4, 7.45, 4.35)
    # The low roofs round the north hall, which meet on a hip at the corner.
    p.append(h.part(s.ring([(-14.4, -29.2), (12.7, -29.2), (12.7, -24.5), (-8.9, -24.5), (-8.9, -1), (-14.4, -1)]), 0, LOW))
    lean([(-15.2, -30), (13, -30)], [(-9.4, -24.7), (13, -24.7)], 2.45, 4.8, LOW)
    lean([(-15.2, -3.8), (-15.2, -30)], [(-8.9, -3.8), (-8.9, -24.3)], 2.45, 4.8, LOW)
    # The low roof along the south hall, and the lower gable at its west end.
    box(-29.7, -8.9, -2.9, .3, 0, LOW)
    lean([(-27.3, -3.8), (-9, -3.8)], [(-27.3, .3), (-9, .3)], 2.45, 3.6, LOW)
    box(-29.7, -27.1, .3, 16.5, 0, LOW)
    lean([(-30, -3.8), (-27.1, -3.8)], [(-30, 9), (-27.1, 9)], 2.45, 6, LOW)
    lean([(-30, 17), (-27.1, 17)], [(-30, 9), (-27.1, 9)], 3.8, 6, LOW)
    # The flat link, with its open court and bowed glass front on the garden.
    link = [(-9.4, -8.7), (15.5, -8.7), (16, -6), (15.8, -2.5), (14.7, 1), (14.7, 3.5), (-7.7, 3.5), (-7.7, .3), (-9.4, .3)]
    q = h.part(s.ring(link), 0, 3.3)
    q[0].append(s.box(2.2, 8.2, -5, -1.2))
    p.append(q)
    outer = [(-15.2, -30), (13, -30), (13, -24.9), (15.7, -24.9), (15.7, -8.3), (16, -6), (15.8, -2.5), (14.9, 1), (14.9, 18.2), (-27.5, 18.2), (-27.5, 17), (-30, 17), (-30, -3.8), (-15.2, -3.8)]
    mark = ['...........',
            '...#.......',
            '..###......',
            '.#####.....',
            '#######.###',
            '#.....#####',
            '######.....',
            '###########',
            '#.#.#######',
            '#.#.##.#.##']
    return {'o': [s.ring(outer)], 'p': p, 'v': 147, 'g': mark}
